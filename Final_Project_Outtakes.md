# Final Project Outtakes

## 1. Executive Summary

FAU students who use electric bicycles, electric scooters, electric unicycles, and similar devices need a clearer way to find permitted storage guidance and report theft, damage, unsafe charging concerns, blocked access, and unavailable storage. Assignment 1 identified the problem from a student-news report about outdoor-storage concerns and from the way responsibility is split among Housing and Residential Education, Parking and Transportation, Facilities, Campus Police, Accessibility, and Campus Safety.

EV Policies is a bounded, reviewable workflow for this problem. A student would receive source-linked policy guidance or submit a structured report with a device type, location, concern, description, and optional evidence. An AI service would propose a category, extract details, identify missing information, and draft a staff summary. The proposal would stay visibly marked as a candidate until an authorized human reviews it. The reviewer could correct the category, request information, select a destination, escalate an urgent concern, or close the report with an explanation.

The architecture selected for the prototype is a human-in-the-loop workflow architecture supported by a policy/source registry, a report and evidence store, and an audit log. This choice fits the problem because the important work is not only generating text. It is moving a report through intake, candidate processing, review, routing, status changes, and a documented outcome while keeping consequential decisions with authorized people.

This report extends Assignment 1 by defining component responsibilities, interfaces, information structures, processing rules, control points, exception handling, and implementation order.

### Change from Assignment 1

The problem and scope remain the same. The main change is that Assignment 2 separates the workflow into explicit components and defines the human-review gate as a required control before an official route or consequential action. This changes the architecture by making candidate AI output, reviewer decisions, status, source references, and audit history separate pieces of information instead of one combined response.
