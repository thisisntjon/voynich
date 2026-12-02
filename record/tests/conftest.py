"""Make a fresh clone's test run readable.

Most tests read the transliterations, which are third-party files and are not in the
repository. Until `python tools/fetch_data.py` has downloaded them, those tests are
reported as skipped with the command to run, instead of failing with FileNotFoundError.
After the fetch they run normally.
"""
from pathlib import Path

import pytest

RECORD = Path(__file__).resolve().parents[1]
DATA = RECORD / "data"

FETCH_HINT = "needs fetched data; run `python tools/fetch_data.py` from record/ first"


def _missing_data(exc):
    name = getattr(exc, "filename", None)
    if not isinstance(exc, FileNotFoundError) or not name:
        return False
    try:
        Path(name).resolve().relative_to(DATA)
    except ValueError:
        return False
    return True


@pytest.hookimpl(wrapper=True)
def pytest_runtest_makereport(item, call):
    # Works for unittest-style tests too: their errors reach pytest as call.excinfo.
    report = yield
    exc = call.excinfo.value if call.excinfo else None
    if report.failed and exc is not None and _missing_data(exc):
        where = Path(exc.filename).resolve().relative_to(RECORD)
        report.outcome = "skipped"
        report.longrepr = (str(item.path), item.location[1] or 0, f"Skipped: {FETCH_HINT} ({where})")
    return report


def pytest_collection_modifyitems(config, items):
    # analyze.english_control() builds its English control text from PROJECTS.md, AGENTS.md
    # and README.md in the folder above record/. Those were the private workspace's own docs;
    # in this repository only the reader README sits there, so the control text is different
    # and the solver test can miss its margin. Known, not hidden: it is reported as xfail.
    for item in items:
        if item.name == "test_solver_beats_random_on_known_cipher":
            item.add_marker(pytest.mark.xfail(
                reason="english_control() reads workspace docs that are not in this repository",
                strict=False))
