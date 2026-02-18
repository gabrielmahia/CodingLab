# CodingLab — Catholic Network Tools

A Python-first, governance-hardened repository for building resilient Catholic parish operations tooling across mixed-connectivity contexts in Kenya (e.g., Westlands, Nairobi and Maralal, Samburu).

## Purpose

This repository hosts a practical MVP for **Catholic Network Tools**: policy-safe, offline-capable network planning support for parish administration workflows.

## Quickstart

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e .[dev]
make lint
make test
python -m Active.catholic_network_tools.cli --name "St. Mary" --location "Westlands" --tier high --backup-power
```

## Repository Structure

```
CodingLab/
├── Active/
├── Experiments/
├── Utilities/
├── Data/{raw,interim,processed,outputs}/
├── Docs/{guides,architecture}/
├── Tests/
├── Scripts/
├── Config/
├── Templates/
└── .github/
```

## Operating Rules

1. Build for constrained infrastructure first; upscale for better-connected sites.
2. Keep raw datasets immutable in `Data/raw/`.
3. Prefer small, reversible pull requests.
4. Protect personally identifiable church records by design.
5. Keep CI green before merge.

## Quality Standards

- Ruff linting
- Pytest smoke and behavior tests
- Pre-commit hooks
- GitHub Actions CI

## IP Protection

- **License reference:** CC BY-NC-ND 4.0 (`LICENSE`)
- **AS-IS disclaimer:** software and documentation are provided without warranty.
- **DEMO vs REAL disclosure:** this repository is a demonstration framework and not a production diocesan system of record.
- **Ownership statement:** all original contents are owned by Gabriel Mahia unless explicitly noted.
- Additional policy: see `Docs/architecture/IP_POLICY.md` and `CONTRIBUTOR_LICENSE_AGREEMENT.md`.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md).

## Security

See [SECURITY.md](SECURITY.md).

## License

Creative Commons Attribution–NonCommercial–NoDerivatives 4.0 International.
