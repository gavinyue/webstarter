.PHONY: install run test check

VENV ?= .venv
PY := $(VENV)/bin/python

install:
	uv venv --python 3.12 $(VENV)
	uv pip install --python $(PY) -e ".[dev]"

run:
	$(PY) -m uvicorn app.main:app --reload

test:
	$(PY) -m pytest -q

check:
	$(PY) -m compileall -q app tests
