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
        self.db.transaction_update.assert_called_once_with(repair.UPDATE)
        self.db.transaction_commit.assert_called_once()
        self.db.query.assert_called_with(repair.SELECT)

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
