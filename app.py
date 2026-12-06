"""Command-line demonstration of the EV Policies vertical slice."""
from ev_policies import ReviewService, run_candidate_processing, submit_report


def show(report):
    print(f"Report: {report.report_id}")
    print(f"Status: {report.status.value}")
    print(f"Candidate: {report.candidate}")
    print("Human review is required before routing.")
    print(f"Audit events: {len(report.audit)}")


def main():
    report = submit_report(
        device_type="e-scooter",
        location="Sample residence-hall outdoor rack",
        concern="storage unavailable",
        description="The assigned rack is full and uncovered.",
        evidence=["sample-rack-photo.jpg"],
    )
    run_candidate_processing(report)
    show(report)
    print("\n--- Human review step ---")
    ReviewService().review(report, reviewer="sample-reviewer", approved_category="unavailable storage")
    show(report)
    print(f"Destination: {report.review['destination']}")
    print("\nBoundary: this prototype does not contact police, certify battery safety, or guarantee storage capacity.")


if __name__ == "__main__":
    main()
