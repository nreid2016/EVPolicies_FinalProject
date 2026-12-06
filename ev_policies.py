"""Bounded EV Policies prototype: candidate assistance plus human review."""
from __future__ import annotations
from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import Enum
from typing import Any
import uuid


class Status(str, Enum):
    SUBMITTED = "submitted"
    NEEDS_INFORMATION = "needs information"
    UNDER_REVIEW = "under review"
    ROUTED = "routed"
    RESOLVED = "resolved"
    CLOSED = "closed"


@dataclass
class Report:
    device_type: str
    location: str
    concern: str
    description: str
    evidence: list[str] = field(default_factory=list)
    report_id: str = field(default_factory=lambda: f"EV-{uuid.uuid4().hex[:8].upper()}")
    created_at: str = field(default_factory=lambda: datetime.now(timezone.utc).isoformat())
    status: Status = Status.SUBMITTED
    candidate: dict[str, Any] | None = None
    review: dict[str, Any] | None = None
    audit: list[dict[str, Any]] = field(default_factory=list)

    def record(self, actor: str, event: str, details: dict[str, Any]) -> None:
        self.audit.append({
            "actor": actor,
            "event": event,
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "details": details,
        })


class CandidateAssistant:
    """Deterministic stand-in for bounded AI candidate output.

    It proposes labels and missing fields only. It never routes, closes,
    certifies safety, identifies suspects, or contacts an outside office.
    """
    KEYWORDS = {
        "theft or loss": ("stolen", "missing", "theft", "taken", "lost"),
        "physical damage": ("damage", "damaged", "broken", "crash"),
        "water exposure": ("rain", "water", "flood", "wet"),
        "unsafe charging concern": ("hot", "smoke", "charging", "charger", "burning"),
        "blocked access": ("ramp", "entrance", "blocked", "accessible", "sidewalk"),
        "improper parking": ("parked", "parking", "doorway", "path"),
        "unavailable storage": ("full", "no space", "unavailable", "rack"),
    }

    def propose(self, report: Report) -> dict[str, Any]:
        text = f"{report.concern} {report.description}".lower()
        category = "general inquiry"
        for label, words in self.KEYWORDS.items():
            if any(word in text for word in words):
                category = label
                break
        missing = []
        if not report.location.strip():
            missing.append("specific location")
        if not report.description.strip():
            missing.append("description")
        if category in {"theft or loss", "physical damage"} and not report.evidence:
            missing.append("identifying details or evidence, if available")
        urgent = any(word in text for word in ("smoke", "burning", "fire", "blocked accessible exit"))
        return {
            "category": category,
            "missing_information": missing,
            "urgent_human_review": urgent,
            "summary": f"Candidate summary: {report.device_type} concern at {report.location}: {report.description}",
            "candidate_status": "pending human review",
        }


class ReviewService:
    ROUTES = {
        "theft or loss": "Campus Police / official theft-report process",
        "physical damage": "Facilities or responsible property office",
        "water exposure": "Housing or Facilities review",
        "unsafe charging concern": "Campus Safety / urgent human review",
        "blocked access": "Facilities and Accessibility review",
        "improper parking": "Parking and Transportation review",
        "unavailable storage": "Housing or Facilities review",
        "general inquiry": "General human review",
    }

    def review(self, report: Report, reviewer: str, approved_category: str | None = None) -> Report:
        if not report.candidate:
            raise ValueError("Candidate output must exist before review")
        category = approved_category or report.candidate["category"]
        if category not in self.ROUTES:
            raise ValueError(f"Unsupported category: {category}")
        route = self.ROUTES[category]
        report.review = {
            "reviewer": reviewer,
            "approved_category": category,
            "destination": route,
            "decision": "approved by human reviewer",
        }
        report.status = Status.ROUTED
        report.record(reviewer, "human_review_and_route", report.review.copy())
        return report


def submit_report(device_type: str, location: str, concern: str, description: str, evidence: list[str] | None = None) -> Report:
    report = Report(device_type, location, concern, description, evidence or [])
    report.record("student", "report_submitted", {"status": report.status.value})
    return report


def run_candidate_processing(report: Report, assistant: CandidateAssistant | None = None) -> Report:
    assistant = assistant or CandidateAssistant()
    report.candidate = assistant.propose(report)
    report.status = Status.UNDER_REVIEW if not report.candidate["missing_information"] else Status.NEEDS_INFORMATION
    report.record("bounded-assistance", "candidate_created", report.candidate.copy())
    return report
