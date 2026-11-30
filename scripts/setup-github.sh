#!/usr/bin/env bash
# Creates labels and milestones for the repository via the GitHub REST API.
# Usage: scripts/setup-github.sh OWNER/REPO
set -euo pipefail
REPO="${1:?usage: $0 OWNER/REPO}"

label() { gh api "repos/$REPO/labels" -f name="$1" -f color="$2" -f description="$3" >/dev/null 2>&1 || echo "label exists: $1"; }
label "requirements" "5319e7" "Requirements engineering work"
label "design"       "1d76db" "UML / architecture / modeling"
label "feature"      "0e8a16" "User-facing functionality"
label "docs"         "c5def5" "Documentation"
label "test"         "fbca04" "Tests"
label "infra"        "bfd4f2" "Build, CI, deployment"
label "user-story"   "d93f0b" "Implements a user story"
label "must"         "b60205" "MoSCoW: Must have"
label "should"       "e99695" "MoSCoW: Should have"
label "could"        "f9d0c4" "MoSCoW: Could have"

milestone() { gh api "repos/$REPO/milestones" -f title="$1" -f description="$2" >/dev/null 2>&1 || echo "milestone exists: $1"; }
milestone "M0 - Inception"                "Vision, scope, stakeholders, repository conventions"
milestone "M1 - Requirements Engineering" "Elicitation, analysis, specification (SRS, user stories, use cases), validation"
milestone "M2 - Design & Modeling"        "UML behavioral and structural diagrams, ER model, architecture"
milestone "M3 - Implementation (MVP)"     "Core features: auth, craft CRUD, search, map, categories, tests"
milestone "M4 - Final Release"            "Ratings & reviews, multiple photos, deployment, presentation"
echo done
