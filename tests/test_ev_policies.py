import unittest
from ev_policies import ReviewService, Status, run_candidate_processing, submit_report


class EVPoliciesTests(unittest.TestCase):
    def test_storage_report_requires_review_before_route(self):
        report = submit_report("e-scooter", "Hall rack", "storage", "Rack is full")
        run_candidate_processing(report)
        self.assertEqual(report.status, Status.UNDER_REVIEW)
        self.assertIsNone(report.review)
        self.assertEqual(report.candidate["candidate_status"], "pending human review")

    def test_human_review_preserves_candidate_and_routes(self):
        report = submit_report("e-bike", "Sample rack", "missing", "Device was stolen", ["sample-photo"])
        run_candidate_processing(report)
        original = report.candidate.copy()
        ReviewService().review(report, "reviewer-1", "theft or loss")
        self.assertEqual(report.status, Status.ROUTED)
        self.assertEqual(report.candidate, original)
        self.assertIn("Campus Police", report.review["destination"])

    def test_charging_concern_flags_urgent_human_review(self):
        report = submit_report("e-bike", "Sample charging area", "charging", "Battery became hot and produced smoke")
        run_candidate_processing(report)
        self.assertTrue(report.candidate["urgent_human_review"])
        self.assertIsNone(report.review)

    def test_ai_failure_boundary_is_not_an_automatic_route(self):
        report = submit_report("e-bike", "Sample location", "damage", "Damage reported")
        self.assertIsNone(report.candidate)
        self.assertEqual(report.status, Status.SUBMITTED)
        self.assertIsNone(report.review)


if __name__ == "__main__":
    unittest.main()
