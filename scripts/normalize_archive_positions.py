"""Inspect or normalize Fasnacht positions or media server URLs using the API container's Jena connection.

The default command prints a deterministic backup. Both rehearsal and apply
require the SHA-256 of that exact file. Only the RDF datatype is changed.
"""
import argparse
import hashlib
import json
import os
import re
from typing import NamedTuple
from urllib.parse import urlsplit

XSD = "http://www.w3.org/2001/XMLSchema#"
GRAPH = "<http://fasnacht.digital/ns/data>"


class Field(NamedTuple):
    """Closed set of reviewed RDF repairs. No SPARQL comes from CLI arguments."""
    name: str
    predicate: str
    shape_graph: str
    scope: str
    source: str
    target: str


POSITIONS = Field("Positions", "<https://schema.org/position>", "<http://fasnacht.digital/ns/shacl>",
                  "?media a <http://fasnacht.digital/ns/ArchiveMediaObject> .", "int", "integer")
SERVER_URLS = Field("Server URLs", "<http://oldap.org/shared#serverUrl>", "<http://oldap.org/shared#shacl>",
                    """VALUES ?class { <http://oldap.org/shared#StagingMediaObject>
                        <http://fasnacht.digital/ns/ArchiveMediaObject>
                        <http://fasnacht.digital/ns/MediaLibraryObject> }
                    ?media a ?class .""", "string", "anyURI")


def pattern(field):
    """Share the exact same scope between inventory, annotation check and update."""
    return f"{field.scope} ?media {field.predicate} ?value ."


def update_query(field):
    """Retype the stored lexical form without rewriting paths or hostnames."""
    return f"""WITH {GRAPH}
DELETE {{ ?media {field.predicate} ?value }}
INSERT {{ ?media {field.predicate} ?canonical }}
WHERE {{
  {pattern(field)}
  FILTER(datatype(?value) = <{XSD}{field.source}>)
  BIND(STRDT(STR(?value), <{XSD}{field.target}>) AS ?canonical)
}}"""


def validate_literal(field, value, datatype):
    """Reject ambiguous, non-canonical or unsafe input before starting any rewrite."""
    if datatype not in (XSD + field.source, XSD + field.target):
        raise ValueError("Unexpected literal datatype")
    if field == POSITIONS:
        if not re.fullmatch(r"0|-?[1-9][0-9]*", value):
            raise ValueError("Unexpected position lexical value")
        if datatype == XSD + "int" and not -(2**31) <= int(value) < 2**31:
            raise ValueError("Invalid xsd:int")
    else:
        url = urlsplit(value)
        if (url.scheme not in {"http", "https"} or not url.hostname or url.username is not None
                or url.query or url.fragment or re.search(r"[\s\x00-\x1f\x7f]", value)
                or url.port == 0):
            raise ValueError("Unexpected media server URL")


def snapshot(query, field=POSITIONS):
    """Keep lexical values and full datatypes. Reject ambiguous or lossy conversions."""
    shape = f"""SELECT DISTINCT ?type WHERE {{ GRAPH {field.shape_graph} {{
      ?shape <http://www.w3.org/ns/shacl#path> {field.predicate} ;
             <http://www.w3.org/ns/shacl#datatype> ?type .
    }} }}"""
    if query(shape)["results"]["bindings"] != [{"type": {"type": "uri", "value": XSD + field.target}}]:
        raise ValueError("Unexpected field schema")
    annotated = f"""ASK {{ GRAPH {GRAPH} {{
      {pattern(field)}
      FILTER(datatype(?value) = <{XSD}{field.source}>)
      ?annotation <http://www.w3.org/1999/02/22-rdf-syntax-ns#reifies> <<( ?media {field.predicate} ?value )>> .
    }} }}"""
    if query(annotated)["boolean"]:
        raise ValueError("Annotated values need separate review")
    result = {}
    select = f"SELECT ?media ?value WHERE {{ GRAPH {GRAPH} {{ {pattern(field)} }} }}"
    for row in query(select)["results"]["bindings"]:
        node, term = row["media"], row["value"]
        iri, value, datatype = node["value"], term["value"], term.get("datatype")
        if node["type"] != "uri" or iri in result:
            raise ValueError("Expected one value per media IRI")
        # SPARQL JSON may omit the datatype on an ordinary xsd:string literal.
        if datatype is None and term["type"] == "literal" and "xml:lang" not in term:
            datatype = XSD + "string"
        validate_literal(field, value, datatype)
        result[iri] = [value, datatype]
    return result


def backup(values):
    """Serialize without volatile timestamps so a changed dataset fails review."""
    return json.dumps(values, sort_keys=True, separators=(",", ":")) + "\n"


def migrate(connection, digest, apply=False, *, field=POSITIONS):
    """Recheck the complete snapshot under the writer lock and verify before commit."""
    connection.transaction_start()
    try:
        before = snapshot(connection.transaction_query, field)
        if hashlib.sha256(backup(before).encode()).hexdigest() != digest:
            raise ValueError("Values changed since backup")
        expected = {iri: [value, XSD + field.target] for iri, (value, _) in before.items()}
        count = sum(before[key] != expected[key] for key in before)
        if count:
            connection.transaction_update(update_query(field))
            if snapshot(connection.transaction_query, field) != expected:
                raise ValueError("Literal verification failed")
    except BaseException:
        connection.transaction_abort()
        raise
    # Never replay an uncertain commit or report it as a rollback.
    if apply and count:
        connection.transaction_commit()
        if snapshot(connection.query, field) != expected:
            raise RuntimeError("Committed but independent verification failed")
    else:
        connection.transaction_abort()
    return count


if __name__ == "__main__":
    from oldaplib.src.jena_connection import JenaConnection

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--server-urls", action="store_true", help="Repair server URLs instead of positions")
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--rehearse", metavar="BACKUP_SHA256")
    modes.add_argument("--apply", metavar="BACKUP_SHA256")
    args = parser.parse_args()
    field = SERVER_URLS if args.server_urls else POSITIONS
    db = JenaConnection(userId=os.environ["OLDAP_AUTH_ADMIN_USER"],
                        credentials=os.environ["OLDAP_AUTH_ADMIN_PASSWORD"])
    if args.apply is None and args.rehearse is None:
        print(backup(snapshot(db.query, field)), end="")
    else:
        print(field.name + ":", migrate(db, args.apply or args.rehearse, args.apply is not None, field=field))
