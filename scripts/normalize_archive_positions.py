"""Inspect or normalize Fasnacht media positions using the API container's Jena connection.

The default command prints a deterministic backup. Both rehearsal and apply
require the SHA-256 of that exact file. Only the RDF datatype is changed.
"""
import argparse
import hashlib
import json
import os
import re

XSD = "http://www.w3.org/2001/XMLSchema#"
GRAPH = "<http://fasnacht.digital/ns/data>"
POSITION = "<https://schema.org/position>"
MEDIA = "<http://fasnacht.digital/ns/ArchiveMediaObject>"
PATTERN = f"?media a {MEDIA} ; {POSITION} ?value ."
LEGACY = f"FILTER(datatype(?value) = <{XSD}int>)"
SELECT = f"""SELECT ?media ?value WHERE {{ GRAPH {GRAPH} {{ {PATTERN} }} }}"""
SHAPE = f"""SELECT DISTINCT ?type WHERE {{ GRAPH <http://fasnacht.digital/ns/shacl> {{
  ?shape <http://www.w3.org/ns/shacl#path> {POSITION} ;
         <http://www.w3.org/ns/shacl#datatype> ?type .
}} }}"""
ANNOTATED = f"""ASK {{ GRAPH {GRAPH} {{
  {PATTERN} {LEGACY}
  ?annotation <http://www.w3.org/1999/02/22-rdf-syntax-ns#reifies> <<( ?media {POSITION} ?value )>> .
}} }}"""
UPDATE = f"""WITH {GRAPH}
DELETE {{ ?media {POSITION} ?value }}
INSERT {{ ?media {POSITION} ?canonical }}
WHERE {{
  {PATTERN} {LEGACY}
  BIND(<{XSD}integer>(?value) AS ?canonical)
}}"""


def snapshot(query):
    """Keep lexical values and full datatypes. Reject ambiguous or lossy conversions."""
    if query(SHAPE)["results"]["bindings"] != [{"type": {"type": "uri", "value": XSD + "integer"}}]:
        raise ValueError("Unexpected position schema")
    if query(ANNOTATED)["boolean"]:
        raise ValueError("Annotated positions need separate review")
    result = {}
    for row in query(SELECT)["results"]["bindings"]:
        node, term = row["media"], row["value"]
        iri, value, datatype = node["value"], term["value"], term.get("datatype")
        if node["type"] != "uri" or iri in result:
            raise ValueError("Expected a unique position per media IRI")
        if datatype not in (XSD + "int", XSD + "integer") or not re.fullmatch(r"0|-?[1-9][0-9]*", value):
            raise ValueError("Unexpected position datatype or lexical value")
        if datatype == XSD + "int" and not -(2**31) <= int(value) < 2**31:
            raise ValueError("Invalid xsd:int")
        result[iri] = [value, datatype]
    return result


def backup(values):
    """Serialize without volatile timestamps so a changed dataset fails review."""
    return json.dumps(values, sort_keys=True, separators=(",", ":")) + "\n"


def migrate(connection, digest, apply=False):
    """Recheck the complete snapshot under the writer lock and verify before commit."""
    connection.transaction_start()
    try:
        before = snapshot(connection.transaction_query)
        if hashlib.sha256(backup(before).encode()).hexdigest() != digest:
            raise ValueError("Positions changed since backup")
        expected = {iri: [value, XSD + "integer"] for iri, (value, _) in before.items()}
        count = sum(before[key] != expected[key] for key in before)
        if count:
            connection.transaction_update(UPDATE)
            if snapshot(connection.transaction_query) != expected:
                raise ValueError("Position verification failed")
    except BaseException:
        connection.transaction_abort()
        raise
    # Never replay an uncertain commit or report it as a rollback.
    if apply and count:
        connection.transaction_commit()
        if snapshot(connection.query) != expected:
            raise RuntimeError("Committed but independent verification failed")
    else:
        connection.transaction_abort()
    return count


if __name__ == "__main__":
    from oldaplib.src.jena_connection import JenaConnection

    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--rehearse", metavar="BACKUP_SHA256")
    modes.add_argument("--apply", metavar="BACKUP_SHA256")
    args = parser.parse_args()
    db = JenaConnection(userId=os.environ["OLDAP_AUTH_ADMIN_USER"],
                        credentials=os.environ["OLDAP_AUTH_ADMIN_PASSWORD"])
    if args.apply is None and args.rehearse is None:
        print(backup(snapshot(db.query)), end="")
    else:
        print("Positions:", migrate(db, args.apply or args.rehearse, args.apply is not None))
