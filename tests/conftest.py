from __future__ import annotations

import re
import tempfile
from datetime import datetime
from pathlib import Path

import pytest
from playwright.sync_api import Page, Playwright

from utils.logger import get_logger

try:
    from pytest_html import extras as html_extras
except ImportError:  # pragma: no cover
    html_extras = None

REPORTS_DIR = Path("reports")
SCREENSHOT_DIR = REPORTS_DIR / "screenshots"

logger = get_logger("conftest")

def _sanitize_nodeid(nodeid: str) -> str:
    return re.sub(r"[^A-Za-z0-9_.-]+", "_", nodeid)


def pytest_addoption(parser: pytest.Parser) -> None:
    parser.addoption(
        "--screenshot-dir",
        action="store",
        default=str(SCREENSHOT_DIR),
        help="Directory for screenshots captured on test failure",
    )


def pytest_configure(config: pytest.Config) -> None:
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    screenshot_dir = Path(config.getoption("--screenshot-dir"))
    screenshot_dir.mkdir(parents=True, exist_ok=True)

    if hasattr(config, "option") and getattr(config.option, "htmlpath", None) is None:
        config.option.htmlpath = str(REPORTS_DIR / "report.html")


@pytest.fixture(scope="session")
def browser_type_launch_args(pytestconfig: pytest.Config) -> dict:
    launch_options: dict = {
        "channel": "chrome",
        "args": [
            "--disable-application-cache",
            "--disk-cache-dir=./tmp_playwright_cache",
            "--window-size=1920,1080"
            ],
    }

    if pytestconfig.getoption("--headed"):
        launch_options["headless"] = False
    return launch_options


@pytest.fixture(scope="session")
def browser_context_args(
    pytestconfig: pytest.Config,
    playwright: Playwright,
    device: str | None,
    base_url: str | None,
    _pw_artifacts_folder: tempfile.TemporaryDirectory,
) -> dict:
    context_args: dict = {}
    if device:
        context_args.update(playwright.devices[device])
    if base_url:
        context_args["base_url"] = base_url

    context_args["viewport"] = {"width": 1920, "height": 1080}

    video_option = pytestconfig.getoption("--video")
    capture_video = video_option in ["on", "retain-on-failure"]
    if capture_video:
        context_args["record_video_dir"] = _pw_artifacts_folder.name

    return context_args


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item: pytest.Item, call: pytest.CallInfo) -> None: # type: ignore
    outcome = yield
    report = outcome.get_result()
    if report.when != "call" or not report.failed:
        return

    page = item.funcargs.get("page")
    if page is None or not isinstance(page, Page):
        return

    screenshot_dir = Path(item.config.getoption("--screenshot-dir"))
    screenshot_dir.mkdir(parents=True, exist_ok=True)

    screenshot_path = screenshot_dir / f"{_sanitize_nodeid(item.nodeid)}_{datetime.now():%Y%m%d_%H%M%S}.png"
    page.screenshot(path=str(screenshot_path), full_page=True)

    if html_extras is not None:
        report.extra = getattr(report, "extra", [])
        report.extra.append(html_extras.image(str(screenshot_path)))


@pytest.fixture(autouse=True)
def print_test_start_end(request):
    logger.info(f"START {request.node.name}")
    yield
    logger.info(f"END {request.node.name}")


def pytest_html_report_title(report: pytest.HtmlReport) -> None:
    report.title = "Mars Air Automation Test Report"
