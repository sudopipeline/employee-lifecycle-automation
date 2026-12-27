
"""Validate operational runbook documentation."""

from pathlib import Path
import re
import sys


PROJECT_ROOT = Path(__file__).resolve().parents[1]
RUNBOOK_DIR = PROJECT_ROOT / "docs" / "runbooks"

REQUIRED_RUNBOOKS = (
    "api-troubleshooting.md",
    "department-transfer.md",
    "employee-offboarding.md",
    "employee-onboarding.md",
    "hardware-recovery.md",
    "partial-failure-recovery.md",
)


def validate_runbook(path):
    """Return a list of structural validation errors."""
    errors = []

    if not path.is_file():
        return ["Required runbook is missing"]

    try:
        content = path.read_text(encoding="utf-8")
    except (OSError, UnicodeError):
        return ["Unable to read runbook as UTF-8"]

    if not content.strip():
        return ["Runbook is empty"]

    if not re.search(r"^#\s+\S", content, re.MULTILINE):
        errors.append("Missing Markdown document title")

    sections = re.findall(
        r"^#{2,6}\s+\S.*$",
        content,
        re.MULTILINE,
    )

    if not sections:
        errors.append("Missing structured section headings")

    body_lines = [
        line for line in content.splitlines()
        if line.strip() and not line.lstrip().startswith("#")
    ]

    if not body_lines:
        errors.append("Missing documentation body")

    return errors


def main():
    """Validate required runbooks and return an exit status."""
    passed = 0
    failed = 0

    print("=" * 60)
    print("OPERATIONAL RUNBOOK VALIDATION")
    print("=" * 60)

    for filename in REQUIRED_RUNBOOKS:
        path = RUNBOOK_DIR / filename
        errors = validate_runbook(path)

        if errors:
            failed += 1
            print(f"[FAIL] {filename}")

            for error in errors:
                print(f"       - {error}")
        else:
            passed += 1
            print(f"[PASS] {filename}")

    print("-" * 60)
    print(f"Total runbooks : {len(REQUIRED_RUNBOOKS)}")
    print(f"Passed         : {passed}")
    print(f"Failed         : {failed}")
    print("-" * 60)

    if failed:
        print("RESULT: VALIDATION FAILED")
        return 1

    print("RESULT: ALL RUNBOOKS PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
