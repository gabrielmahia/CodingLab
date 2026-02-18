"""Smoke tests validating repository and Catholic Network Tools MVP."""

from pathlib import Path

from Active.catholic_network_tools.models import ConnectivityTier, ParishSite
from Active.catholic_network_tools.planner import build_sync_plan

ROOT = Path(__file__).resolve().parent.parent

REQUIRED_DIRS = [
    "Active",
    "Experiments",
    "Utilities",
    "Data/raw",
    "Data/interim",
    "Data/processed",
    "Data/outputs",
    "Docs/guides",
    "Docs/architecture",
    "Tests",
    "Scripts",
    "Config",
    "Templates",
    ".github/workflows",
    ".github/ISSUE_TEMPLATE",
]

REQUIRED_FILES = [
    "README.md",
    "LICENSE",
    "SECURITY.md",
    "CONTRIBUTING.md",
    "CODE_OF_CONDUCT.md",
    "CHANGELOG.md",
    ".gitignore",
    ".env.example",
    "Makefile",
    "pyproject.toml",
    ".pre-commit-config.yaml",
    "CONTRIBUTOR_LICENSE_AGREEMENT.md",
    "Docs/architecture/IP_POLICY.md",
]


class TestRepositoryBaseline:
    def test_required_directories_exist(self):
        for directory in REQUIRED_DIRS:
            assert (ROOT / directory).is_dir(), f"Missing required directory: {directory}"

    def test_required_files_exist(self):
        for file in REQUIRED_FILES:
            assert (ROOT / file).is_file(), f"Missing required file: {file}"


class TestGovernance:
    def test_security_instructions_exact(self):
        security = (ROOT / "SECURITY.md").read_text()
        assert "Reporting a Vulnerability" in security
        assert "If you discover an error:" in security
        assert "DO NOT open a public issue." in security
        assert "contact@aikungfu.dev" in security

    def test_readme_has_ip_disclosures(self):
        readme = (ROOT / "README.md").read_text()
        for marker in ["License reference", "AS-IS disclaimer", "DEMO vs REAL", "Ownership"]:
            assert marker in readme


class TestPlannerBehavior:
    def test_high_connectivity_site(self):
        site = ParishSite("St. Austin", "Westlands", ConnectivityTier.HIGH, True)
        plan = build_sync_plan(site)
        assert plan.sync_window == "every_15_minutes"
        assert plan.max_payload_kb == 1024
        assert plan.requires_operator_review is False

    def test_low_connectivity_site_without_backup_power(self):
        site = ParishSite("Holy Family", "Maralal", ConnectivityTier.LOW, False)
        plan = build_sync_plan(site)
        assert plan.sync_window == "nightly"
        assert plan.max_payload_kb == 128
        assert plan.requires_operator_review is True
