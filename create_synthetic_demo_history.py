#!/usr/bin/env python
# Python 3.5+ compatible.
#
# Creates a SEPARATE, clearly labeled synthetic demonstration repository.
# It does not modify the source repository.
#
# All generated commits are explicitly marked as simulated. Do not present
# this repository as a record of actual employment or historical work.

from __future__ import print_function

import os
import random
import shutil
import subprocess
import sys
from datetime import datetime, timedelta

SOURCE_DIR = os.path.abspath(os.getcwd())
TARGET_DIR = os.path.join(os.path.dirname(SOURCE_DIR), "Interns-Synthetic-Demo")
RNG_SEED = 20261206

MILESTONES = [
    ("2015-02-12", "Set up a small Java and SQL application foundation",
     "Add basic Java modules and document the demo application structure."),
    ("2015-06-24", "Add structured data validation examples",
     "Add input validation examples and cover common invalid-data cases."),
    ("2015-11-18", "Improve service-layer organization",
     "Separate application logic from data access in the demo modules."),
    ("2016-03-09", "Add reusable backend utilities",
     "Introduce shared helpers for parsing, validation, and error handling."),
    ("2016-08-16", "Expand SQL data handling examples",
     "Document relational data operations and add query-focused examples."),
    ("2016-12-07", "Add unit test coverage for core utilities",
     "Add focused tests for the foundational application utilities."),
    ("2017-03-21", "Introduce reusable JavaScript interface helpers",
     "Add small frontend helpers and clarify their expected inputs."),
    ("2017-07-13", "Build responsive page components",
     "Improve the demo interface layout for narrow and wide screens."),
    ("2017-11-29", "Refactor repeated UI behavior",
     "Extract shared interface behavior into reusable components."),
    ("2018-04-17", "Add React component examples",
     "Organize the frontend examples around focused React components."),
    ("2018-09-05", "Improve component state handling",
     "Simplify state updates and make UI behavior easier to test."),
    ("2018-12-11", "Document frontend conventions",
     "Add notes for component structure, naming, and maintainability."),
    ("2019-03-14", "Introduce TypeScript to selected frontend modules",
     "Add typed interfaces for key frontend data structures."),
    ("2019-06-27", "Add REST API request and response examples",
     "Document request validation and consistent response mapping."),
    ("2019-10-08", "Connect application examples to PostgreSQL",
     "Add sample persistence patterns for structured application data."),
    ("2020-02-19", "Improve API error handling",
     "Handle validation failures and service errors consistently."),
    ("2020-05-26", "Expand Jest test coverage",
     "Add tests for UI behavior and API-facing frontend utilities."),
    ("2020-09-16", "Add continuous integration configuration examples",
     "Document automated checks and a basic build validation workflow."),
    ("2020-12-03", "Refactor shared application modules",
     "Reduce duplicated logic and clarify module boundaries."),
    ("2021-03-11", "Improve API contract documentation",
     "Add clearer examples for payloads, validation, and error responses."),
    ("2021-06-22", "Add integration test scenarios",
     "Cover interactions between application services and persistence."),
    ("2021-10-14", "Standardize build and test steps",
     "Document repeatable local checks and CI validation steps."),
    ("2021-12-09", "Prepare a full-stack workflow example",
     "Connect frontend, service, and data-layer examples in the demo."),
    ("2022-02-17", "Add .NET service structure examples",
     "Introduce a clearly separated service layer in the demo backend."),
    ("2022-05-25", "Add ASP.NET Core API examples",
     "Document endpoint organization and request model validation."),
    ("2022-09-08", "Connect typed frontend workflows to API examples",
     "Align frontend request models with documented API contracts."),
    ("2022-12-13", "Add automated backend test examples",
     "Introduce xUnit-style test organization for service behavior."),
    ("2023-03-16", "Improve payment workflow domain modeling",
     "Clarify transaction states and validation rules in the demo domain."),
    ("2023-06-21", "Add Redis caching patterns",
     "Document cache boundaries and safe handling of changing state."),
    ("2023-09-12", "Expand PostgreSQL persistence examples",
     "Improve data access examples and transaction-oriented tests."),
    ("2023-12-06", "Add frontend payment-state tests",
     "Cover loading, validation, success, and failure UI states."),
    ("2024-02-20", "Refine service API contracts",
     "Make service inputs and outputs more consistent across modules."),
    ("2024-05-15", "Add container build examples",
     "Document a repeatable Docker build for the sample application."),
    ("2024-08-27", "Add Kubernetes deployment configuration examples",
     "Add illustrative manifests and notes for workload configuration."),
    ("2024-11-19", "Document YAML pipeline stages",
     "Describe build, test, and release validation stages."),
    ("2025-02-13", "Improve deployment health-check examples",
     "Document readiness checks and basic service health signals."),
    ("2025-05-22", "Add AI-assisted tool workflow examples",
     "Introduce a small, clearly documented tool-calling demo."),
    ("2025-08-14", "Document Model Context Protocol concepts",
     "Add a demo guide for connecting tools through a structured protocol."),
    ("2025-11-20", "Add reusable task workflow definitions",
     "Organize repeatable development tasks into small reusable steps."),
    ("2026-02-18", "Improve repository exploration workflow examples",
     "Add examples for navigating project structure and locating code."),
    ("2026-05-12", "Add human-review checkpoints to AI workflows",
     "Document validation and review steps for generated changes."),
    ("2026-08-25", "Polish end-to-end demo documentation",
     "Clarify how the frontend, backend, tests, and deployment examples fit together."),
    ("2026-11-18", "Refresh the synthetic portfolio demonstration",
     "Review the demo notes and make the simulated nature explicit."),
]

def run_git(repo, args, env=None):
    command = ["git", "-C", repo] + list(args)
    try:
        return subprocess.check_output(
            command, stderr=subprocess.STDOUT, env=env
        ).decode("utf-8", "replace").strip()
    except subprocess.CalledProcessError as exc:
        output = exc.output.decode("utf-8", "replace")
        raise RuntimeError("Command failed: {0}\n{1}".format(
            " ".join(command), output
        ))

def write_text(path, content):
    parent = os.path.dirname(path)
    if parent and not os.path.isdir(parent):
        os.makedirs(parent)
    with open(path, "w") as handle:
        handle.write(content)

def main():
    if not os.path.isdir(os.path.join(SOURCE_DIR, ".git")):
        print("ERROR: Run this script from the source Git repository root.")
        return 1

    if os.path.exists(TARGET_DIR):
        print("ERROR: Target already exists: {0}".format(TARGET_DIR))
        print("Choose a different target or move the existing directory yourself.")
        return 1

    print("Source repository: {0}".format(SOURCE_DIR))
    print("New demo repository: {0}".format(TARGET_DIR))
    print("Copying project files without copying Git metadata...")

    ignored = shutil.ignore_patterns(
        ".git", "__pycache__", "*.pyc", ".pytest_cache", ".venv", "venv"
    )
    shutil.copytree(SOURCE_DIR, TARGET_DIR, ignore=ignored)

    # Remove any accidentally copied nested repository metadata.
    nested_git = os.path.join(TARGET_DIR, "Interns", ".git")
    if os.path.isdir(nested_git):
        shutil.rmtree(nested_git)

    run_git(TARGET_DIR, ["init"])
    run_git(TARGET_DIR, ["config", "user.name", "Synthetic Demo Generator"])
    run_git(TARGET_DIR, ["config", "user.email", "synthetic-demo@example.invalid"])

    readme = """# Synthetic Portfolio Demonstration

**IMPORTANT: This repository and its Git history are simulated demonstration data.**

The commit dates and commit messages were generated by a script. They do not
represent actual work performed for any employer, school, client, or project.
The technical themes are inspired by technologies listed in a resume and are
included only to demonstrate repository organization and Git workflows.

Do not represent this repository or its commit history as authentic employment
history, verified professional experience, or real historical contributions.

To regenerate, use the generator script from the source project directory.
"""
    write_text(os.path.join(TARGET_DIR, "SYNTHETIC-DEMO-NOTICE.md"), readme)

    timeline_path = os.path.join(TARGET_DIR, "SYNTHETIC-DEMO-TIMELINE.md")
    write_text(
        timeline_path,
        "# Synthetic Demo Timeline\n\n"
        "Every entry below is simulated demonstration data, not a record of "
        "historical work.\n\n"
    )

    # Start with a clearly labeled snapshot commit at the first timeline date.
    first_date = datetime.strptime(MILESTONES[0][0], "%Y-%m-%d")
    env = os.environ.copy()
    initial_stamp = first_date.strftime("%Y-%m-%dT12:00:00")
    env["GIT_AUTHOR_DATE"] = initial_stamp
    env["GIT_COMMITTER_DATE"] = initial_stamp

    run_git(TARGET_DIR, ["add", "-A"])
    run_git(TARGET_DIR, [
        "commit", "-m",
        "[SIMULATED DEMO] Create initial portfolio project snapshot"
    ], env=env)

    rng = random.Random(RNG_SEED)
    for index, item in enumerate(MILESTONES):
        date_text, title, detail = item
        date_value = datetime.strptime(date_text, "%Y-%m-%d")

        # Use a varied daytime hour. The date itself is fixed by the demo plan.
        hour = rng.choice([9, 10, 11, 13, 14, 15, 16])
        minute = rng.choice([5, 12, 18, 27, 34, 42, 51])
        stamp = date_value.replace(hour=hour, minute=minute).strftime(
            "%Y-%m-%dT%H:%M:%S"
        )

        with open(timeline_path, "a") as handle:
            handle.write(
                "- {0}: **{1}** — {2}\n".format(date_text, title, detail)
            )

        env = os.environ.copy()
        env["GIT_AUTHOR_DATE"] = stamp
        env["GIT_COMMITTER_DATE"] = stamp

        run_git(TARGET_DIR, ["add", "SYNTHETIC-DEMO-TIMELINE.md"])
        run_git(TARGET_DIR, [
            "commit", "-m", "[SIMULATED DEMO] " + title
        ], env=env)

        if (index + 1) % 10 == 0:
            print("Created {0} of {1} simulated milestone commits...".format(
                index + 1, len(MILESTONES)
            ))

    print("")
    print("Finished. Created {0} simulated milestone commits plus the initial snapshot.".format(
        len(MILESTONES)
    ))
    print("Demo repository: {0}".format(TARGET_DIR))
    print("")
    print("Verify with:")
    print('  git -C "{0}" log --date=short --pretty=format:"%ad %s"'.format(TARGET_DIR))
    print("")
    print("All commit messages are marked [SIMULATED DEMO].")
    return 0

if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as error:
        print("ERROR: {0}".format(error))
        sys.exit(1)
