# Deployment Guide (MVP)

## Runtime model

- Python 3.10+
- Stateless planner runtime
- CLI-driven operation for parish IT operator

## Suggested operating profile

- Westlands-like site: `--tier high`
- Maralal-like site: `--tier low` with offline-first process controls

## Example

```bash
python -m Active.catholic_network_tools.cli --name "Holy Family" --location "Maralal" --tier low
```
