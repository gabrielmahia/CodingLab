"""Smoke tests to validate CodingLab repository structure and standards."""

from pathlib import Path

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
    "Makefile",
    "pyproject.toml",
    ".pre-commit-config.yaml",
]

README_REQUIRED_SECTIONS = [
    "## Purpose",
    "## Quickstart",
    "## Repository Structure",
    "## Operating Rules",
    "## Quality Standards",
    "## Contributing",
    "## Security",
    "## License",
]


class TestDirectoryStructure:
    """Validate that all required directories exist."""

    def test_required_directories_exist(self):
        for d in REQUIRED_DIRS:
            path = ROOT / d
            assert path.is_dir(), f"Required directory missing: {d}"

    def test_gitkeep_in_empty_dirs(self):
        keepable = [
            "Active",
            "Experiments",
            "Utilities",
            "Data/raw",
            "Scripts",
            "Config",
            "Templates",
        ]
        for d in keepable:
            gitkeep = ROOT / d / ".gitkeep"
            assert gitkeep.exists(), f".gitkeep missing in {d}"


class TestGovernanceFiles:
    """Validate that all governance files exist and contain required content."""

    def test_required_files_exist(self):
        for f in REQUIRED_FILES:
            path = ROOT / f
            assert path.is_file(), f"Required file missing: {f}"

    def test_readme_has_required_sections(self):
        readme = (ROOT / "README.md").read_text()
        for section in README_REQUIRED_SECTIONS:
            assert section in readme, f"README.md missing section: {section}"

    def test_license_is_cc_by_nc_nd(self):
        license_text = (ROOT / "LICENSE").read_text()
        assert "NonCommercial" in license_text
        assert "NoDerivatives" in license_text

    def test_security_has_contact(self):
        security = (ROOT / "SECURITY.md").read_text()
        assert "contact@aikungfu.dev" in security
        assert "DO NOT open a public issue" in security


class TestEngineering:
    """Validate engineering baseline configuration."""

    def test_gitignore_covers_essentials(self):
        gitignore = (ROOT / ".gitignore").read_text()
        for pattern in ["__pycache__", ".env", ".venv", ".DS_Store"]:
            assert pattern in gitignore, f".gitignore missing pattern: {pattern}"

    def test_ci_workflow_exists(self):
        ci = ROOT / ".github" / "workflows" / "ci.yml"
        assert ci.is_file(), "CI workflow missing"
        content = ci.read_text()
        assert "ruff" in content
        assert "pytest" in content

    def test_pyproject_toml_valid(self):
        pyproject = (ROOT / "pyproject.toml").read_text()
        assert "[tool.ruff]" in pyproject
        assert "[tool.pytest.ini_options]" in pyproject
