.PHONY: setup lint test

setup:
	python -m pip install --upgrade pip
	pip install -e .[dev]

lint:
	ruff check .
	ruff format --check .

test:
	pytest -q
