from unittest import TestCase
from datetime import date
from src.starter import check_eligibility


class StarterTest(TestCase):
    def test_open_deadline_and_missing_documents(self):
        result = check_eligibility(today=date(2027, 1, 1), deadline=date(2027, 1, 1),
                                   citizenship="pk", level="Masters", allowed_citizenships={"PK"},
                                   allowed_levels={"masters"}, required_documents=["CV", "Transcript"],
                                   available_documents=["CV"])
        self.assertEqual(result, {"eligible": True, "reasons": [],
                                  "missing_documents": ["Transcript"]})

    def test_expired_and_restricted(self):
        result = check_eligibility(today=date(2027, 1, 2), deadline=date(2027, 1, 1),
                                   citizenship="PK", level="Masters", allowed_citizenships={"GB"},
                                   allowed_levels=None, required_documents=[], available_documents=[])
        self.assertFalse(result["eligible"])
        self.assertEqual(len(result["reasons"]), 2)
