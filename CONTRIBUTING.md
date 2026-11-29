# Contributing

Bug reports and small pull requests are welcome.

```bash
python -m venv .venv && .venv/bin/pip install -e ".[dev]"
.venv/bin/pytest -q
.venv/bin/ruff check .
```

New faults or checks need a test that shows an agent failing them and an agent passing them. Keep the core free of dependencies: standard library only.

Shortcuts: `make install`, `make test`, `make lint`, `make demo`, and `make double` for a two-fault sweep of the safe agent.

If you change a fault, a check or a flag, update the matching guide in `docs/`.
