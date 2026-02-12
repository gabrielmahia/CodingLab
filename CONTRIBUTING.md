# Contributing to CodingLab

Thank you for your interest in contributing.

## How to Contribute

### Issues

Issues are welcome. Please use the provided issue templates when possible:

- **Bug Report** — for reporting errors or unexpected behavior
- **Feature Request** — for suggesting new experiments or improvements

### Pull Requests

This repository follows a **controlled PR posture**:

1. **Fork** the repository.
2. **Create a feature branch** from `main`.
3. **Make your changes** following the project conventions.
4. **Ensure CI passes** — run `make lint` and `make test` locally before pushing.
5. **Open a PR** with a clear description of the change.

### Code Standards

- Python code must pass [Ruff](https://docs.astral.sh/ruff/) linting.
- All new functionality should include tests.
- Follow existing project structure and naming conventions.

### What We Accept

- Bug fixes
- Test improvements
- Documentation improvements
- New experiments (in `Experiments/` with their own README)

### What Requires Discussion First

- Structural changes to the repository
- New top-level directories
- Changes to CI/CD configuration
- License or governance changes

Open an issue to discuss before submitting a PR for these.
