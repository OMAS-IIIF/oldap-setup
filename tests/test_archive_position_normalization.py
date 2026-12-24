"""Isolated tests for the review and transaction boundaries of the position repair."""
import hashlib
import importlib.util
from pathlib import Path
import unittest
from unittest.mock import Mock

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('repair', ROOT / 'scripts/normalize_archive_positions.py')
repair = importlib.util.module_from_spec(spec)
spec.loader.exec_module(repair)


def responses(*rows, annotated=False):
    """Simulate the shape check, annotation guard and SELECT response."""
    return [
        {"results": {"bindings": [{"type": {"type": "uri", "value": repair.XSD + "integer"}}]}},
        {"boolean": annotated},
        {"results": {"bindings": [
            {"media": {"type": "uri", "value": iri},
             "value": {"value": value, "datatype": repair.XSD + kind}}
            for iri, value, kind in rows
        ]}},
    ]


class PositionRepairTest(unittest.TestCase):
    before = [("urn:a", "0", "int"), ("urn:b", "-2", "integer")]
    after = [("urn:a", "0", "integer"), ("urn:b", "-2", "integer")]

    def setUp(self):
        self.db = Mock()
        self.db.transaction_query.side_effect = responses(*self.before) + responses(*self.after)
        self.db.query.side_effect = responses(*self.after)
        self.digest = hashlib.sha256(repair.backup({
            iri: [value, repair.XSD + kind] for iri, value, kind in self.before
        }).encode()).hexdigest()

    def test_rehearsal_rolls_back(self):
        self.assertEqual(repair.migrate(self.db, self.digest), 1)
        self.db.transaction_abort.assert_called_once()
        self.db.transaction_commit.assert_not_called()

    def test_apply_checks_committed_state(self):
        self.assertEqual(repair.migrate(self.db, self.digest, apply=True), 1)
        self.db.transaction_update.assert_called_once_with(repair.update_query(repair.POSITIONS))
        self.db.transaction_commit.assert_called_once()
        self.assertIn(repair.POSITIONS.predicate, self.db.query.call_args.args[0])

    def test_stale_review_cannot_write(self):
        with self.assertRaisesRegex(ValueError, "since backup"):
            repair.migrate(self.db, "invalid", apply=True)
        self.db.transaction_update.assert_not_called()
        self.db.transaction_abort.assert_called_once()

    def test_no_op_or_lost_value_cannot_commit(self):
        for result in (self.before, self.after[:1]):
            self.db.transaction_query.side_effect = responses(*self.before) + responses(*result)
            with self.assertRaisesRegex(ValueError, "verification"):
                repair.migrate(self.db, self.digest, apply=True)
        self.db.transaction_commit.assert_not_called()

    def test_unsafe_inputs(self):
        for inputs in (responses(*self.before, annotated=True), responses(*self.before, *self.before),
                       responses(("urn:a", "01", "int")), responses(("urn:a", "0", "string"))):
            with self.assertRaises(ValueError):
                repair.snapshot(Mock(side_effect=inputs))

    def test_uncertain_commit_not_replayed_or_aborted(self):
        self.db.transaction_commit.side_effect = TimeoutError()
        with self.assertRaises(TimeoutError):
            repair.migrate(self.db, self.digest, apply=True)
        self.db.transaction_commit.assert_called_once()
        self.db.transaction_abort.assert_not_called()


class ServerUrlRepairTest(unittest.TestCase):
    """Cover Jena's untyped JSON strings and exact preservation of server URLs."""

    def rows(self, canonical=False):
        rows = responses(("urn:old", "https://media.example/iiif/3/", "anyURI"),
                         ("urn:valid", "http://localhost:8088/", "anyURI"))
        rows[0]["results"]["bindings"][0]["type"]["value"] = repair.XSD + "anyURI"
        if not canonical:
            rows[2]["results"]["bindings"][0]["value"] = {
                "type": "literal", "value": "https://media.example/iiif/3/"
            }
        return rows

    def test_exact_retyping_and_repeat(self):
        for canonical in (False, True):
            db = Mock()
            data = repair.snapshot(Mock(side_effect=self.rows(canonical)), repair.SERVER_URLS)
            digest = hashlib.sha256(repair.backup(data).encode()).hexdigest()
            db.transaction_query.side_effect = self.rows(canonical) + self.rows(True)
            db.query.side_effect = self.rows(True)
            count = repair.migrate(db, digest, apply=True, field=repair.SERVER_URLS)
            if canonical:
                self.assertEqual(count, 0)
                db.transaction_update.assert_not_called()
                db.transaction_commit.assert_not_called()
            else:
                self.assertEqual(count, 1)
                db.transaction_update.assert_called_once_with(repair.update_query(repair.SERVER_URLS))
                db.transaction_commit.assert_called_once()

    def test_rejects_malformed_or_nonliteral_urls(self):
        for term in ({"type": "uri", "value": "https://media.example/"},
                     {"type": "literal", "value": "https://media.example/", "xml:lang": "de"},
                     {"type": "literal", "value": "https://media.example/a b"},
                     {"type": "literal", "value": "https://user:password@media.example/"},
                     {"type": "literal", "value": "file:///tmp/test"}):
            rows = self.rows()
            rows[2]["results"]["bindings"][0]["value"] = term
            with self.assertRaises(ValueError):
                repair.snapshot(Mock(side_effect=rows), repair.SERVER_URLS)

    def test_rejects_path_change_before_commit(self):
        db = Mock()
        data = repair.snapshot(Mock(side_effect=self.rows()), repair.SERVER_URLS)
        digest = hashlib.sha256(repair.backup(data).encode()).hexdigest()
        altered = self.rows(True)
        altered[2]["results"]["bindings"][0]["value"]["value"] = "https://media.example/"
        db.transaction_query.side_effect = self.rows() + altered
        with self.assertRaisesRegex(ValueError, "verification"):
            repair.migrate(db, digest, apply=True, field=repair.SERVER_URLS)
        db.transaction_abort.assert_called_once()
        db.transaction_commit.assert_not_called()
