# Running aftershock in CI

aftershock exits with 1 when any action happened twice, never happened, or
the agent never finished. So it can stop a change from merging.

Add a step after your own tests:

```yaml
- run: pip install git+https://github.com/patkusch/aftershock@v0.2.1
- run: aftershock sweep tests/billing_task.json --md aftershock.md -- python my_agent.py
- if: always()
  run: cat aftershock.md >> "$GITHUB_STEP_SUMMARY"
```

The last step puts the results table on the run's summary page, even when the
sweep fails.

Tips:

- Keep the sweep to your riskiest task. A four-step task takes about 16 runs.
- Leave `--double` for a nightly run: it takes ten times longer.
- If your agent calls a language model, CI needs that model. A scripted
  stand-in, like the fake model in `tests/`, keeps CI fast and free.
