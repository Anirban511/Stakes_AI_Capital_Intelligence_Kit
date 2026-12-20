# Works with GNU make on Windows (Git Bash) or macOS/Linux.
PY := $(if $(wildcard .venv/Scripts/python.exe),.venv/Scripts/python,.venv/bin/python)

.PHONY: install check test coverage-probe

install:
	$(PY) -m pip install -e ".[dev]"

check:
	$(PY) -m ruff check src scripts tests

test:
	$(PY) -m pytest -q

# Phase 0: evidence-based source coverage matrix (hits SEC EDGAR, cached after first run)
coverage-probe:
	$(PY) scripts/phase0_coverage_probe.py
