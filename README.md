# CodingLab

A structured personal coding laboratory for experiments, prototypes, utilities, and applied learning.

## Purpose

CodingLab is a governed monorepo for organizing coding experiments, active projects, reusable utilities, and technical documentation. It enforces quality standards through automated linting, testing, and CI/CD while remaining lightweight enough for rapid experimentation.

## Quickstart

```bash
# Clone
git clone https://github.com/gabrielmahia/CodingLab.git
cd CodingLab

# Setup environment
make setup

# Run linter
make lint

# Run tests
make test
```

## Repository Structure

```
CodingLab/
├── Active/            # Current, actively developed projects
├── Experiments/       # Exploratory code and prototypes
├── Utilities/         # Reusable tools and helper modules
├── Data/
│   ├── raw/           # Immutable source data
│   ├── interim/       # Intermediate transformed data
│   ├── processed/     # Final processed datasets
│   └── outputs/       # Generated outputs (gitignored)
├── Docs/
│   ├── guides/        # How-to guides and tutorials
│   └── architecture/  # Design docs and ADRs
├── Tests/             # Smoke and integration tests
├── Scripts/           # Automation and utility scripts
├── Config/            # Configuration files
├── Templates/         # Project and file templates
└── .github/           # CI/CD workflows and issue templates
```

## Operating Rules

1. **Every experiment gets its own folder** under `Experiments/` with a README.
2. **Promoted experiments** move to `Active/` when they mature.
3. **Reusable code** is extracted into `Utilities/`.
4. **Raw data is immutable** — never modify files in `Data/raw/`.
5. **All PRs require passing CI** — linting (ruff) and tests (pytest).
6. **Secrets never enter the repo** — use `.env` files (gitignored).

## Quality Standards

- **Linter**: [Ruff](https://docs.astral.sh/ruff/) for Python
- **Tests**: [pytest](https://docs.pytest.org/) for smoke and unit tests
- **Pre-commit**: Hooks for formatting, trailing whitespace, and lint
- **CI/CD**: GitHub Actions on every push and PR

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

## Security

See [SECURITY.md](SECURITY.md) for vulnerability reporting.

## License

This work is licensed under [CC BY-NC-ND 4.0](LICENSE).
