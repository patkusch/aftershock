# Changelog

## [0.2.3](https://github.com/patkusch/aftershock/releases/tag/v0.2.3) (2026-12-22)

- An agent that wrote an amount with the sign after it (`10 €`) or with a currency code (`GBP 10`, `10 USD`) was marked as charging the wrong amount. These now match the plain number.
- A task whose `prompt` was missing text, or whose `customers` was a list, crashed once the agent was being started. Both are now refused before the run, with a plain message.
- A task whose expected step had `"match": null` or a list crashed after the agent had already run. It is now refused before the run, with a plain message.
- In the `--md` table, a `|` in a customer name, address or file path split the row into extra columns. It is now escaped.
- `aftershock run --fault crash-after@99` on an agent that makes 4 calls said PASS and exited 0, although nothing was crash-tested. It now says the fault never fired and exits with 2.
- A task file saved with a byte-order mark (Notepad and some Windows editors add one) could not be read. It now loads.
- A request with a broken `Content-Length` header got no answer: text such as `abc` crashed the fake service, and `-1` left it waiting. Both now get a 400 error.
- A tool call with a list or object where text belongs (`"customer": ["cus_42"]`) crashed the fake service, and the agent never got an answer, which looked like a crash fault that nobody planned. It now gets a 400 error saying the field must be text.
- A task that expected the same action twice (two months billed at the same price, say) passed when the agent did it only once, and reported two duplicates when it did it exactly twice. Each expected step now needs an action of its own.
- A crash fault killed only the wrapper (`sh -c`, `npx`, `uv run`), not the agent it had started, so the "killed" agent went on calling tools. It now stops the agent too.
- An agent started through a wrapper (`sh -c`, `npx`, `uv run`) kept running after its time was up, and the run waited for it to finish on its own. A timeout now stops the wrapper and everything it started.
- Demo script: the "9 of 16 crash tests passed" line comes in the middle of the sweep output, with the failures grouped after it, so the script now says to scroll up to it.
- `--restarts -1` ran the agent no times and then reported that it never finished. It is now refused.
- `--timeout 0` killed the agent the moment it started, every time, so every test failed. A timeout of zero or less is now refused.
- `sweep --faults ""` ran only the clean run and could look like a pass with no crash tests at all. An empty list is now refused.
- A `--json` or `--md` path in a folder that does not exist was found only after the whole sweep had run, and the results were lost in a traceback. It is now checked first.
- A task file that was a list, or whose expected steps were plain words, crashed with a Python error. It is now a plain message.
- An agent that charged "$10" or "€10" for an expected 10 was marked as charging the wrong amount and missing the right one. Only the £ sign was understood.

## [0.2.2](https://github.com/patkusch/aftershock/releases/tag/v0.2.2) (2026-12-10)

- A command that cannot be started (for example `python` on a Mac that only has `python3`) is now a plain message, not a traceback.
- When the agent fails without any fault, the report shows the last lines it printed.
- When the agent made no calls, the report says no crash tests ran, instead of "0 of 0 passed".
- Demo script: set-up steps, numbers said the way the screen shows them, a last step that runs, and what to do if something goes wrong.

## [0.2.1](https://github.com/patkusch/aftershock/releases/tag/v0.2.1) (2026-11-29)

- Two-customer example agent, checked in CI (32 of 32 crash tests).
- Three-minute demo script.
- gemma3 12B readings across the same four setups.
- Guides to idempotency keys and two-fault runs, and a glossary.
- CI also runs the shell example and tests Python 3.14.

## [0.2.0](https://github.com/patkusch/aftershock/releases/tag/v0.2.0) (2026-11-25)

- `--double`: try every pair of faults in one run, and name failures that only show up when two things break.
- `--fault` takes several faults, e.g. `crash-after@2,timeout@5`.
- Shell example agent with curl, passes every crash test.
- Guides to the four faults and to writing task files.
- Two-customer example task.
- Security policy, contributing guide, issue templates, Dependabot and tidier CI.

## 0.1.0 (2026-11-25)

- First release: four faults (crash before, crash after, timeout, error), restarts, and checks for duplicate, missing, unexpected and unfinished actions.
- `aftershock demo` with three built-in agents.
- Language-model agent on Ollama, with memory and careful switches.
- First reading: gemma3 4B across four setups.
