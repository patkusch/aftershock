# Three-minute demo

A script for showing aftershock live, for example at a hack day.

## Before you start (do this at home, not on stage)

```bash
git clone https://github.com/patkusch/aftershock
cd aftershock
python3 -m venv .venv
source .venv/bin/activate
pip install .
aftershock demo
```

The last line is your rehearsal. It needs no network, no model and no key, and takes a few seconds. Leave that terminal open, make the text large, and widen the window: the failure lines are long.

## The demo

**1. The problem (30 seconds).** Agents crash and get restarted. If that
happens halfway through a job, many agents redo work they already did. For a
billing agent, that means charging the customer twice.

**2. Run the demo (60 seconds).**

```bash
aftershock demo
```

Point at the three agents. The screen shows how many crash tests each one **passed**, so say it that way:

- `naive` remembers nothing: **9 of 16**. It redoes everything after any crash.
- `resumes` saves its progress: **12 of 16**. The payment went through, but the agent was killed before it heard back, so it charges again.
- `safe` saves progress and sends a fixed label with each action: **16 of 16**.

**3. A real model (60 seconds).** Show the readings table in the README (nothing
to run; the results were recorded earlier). Point at the **Both** row: even
with memory and told to check first, the 4B model passed 20 of 24 and the 12B
passed 21 of 24. Both sizes claimed they had charged the customer when the
payment had failed. Both looked up past charges, saw the charge, and charged
again. The bigger model did a little better but made the same mistakes.

**4. The ask (30 seconds).** Show it testing one agent from outside, which is
how people use it on their own:

```bash
aftershock sweep aftershock/demo/invoice.json -- python3 aftershock/demo/agents/naive.py
```

It prints one line per crash test, then `9 of 16 crash tests passed.`, then the
failures grouped by what went wrong. Scroll up to the summary line if it has
scrolled off. Then say: swap in your task file and your agent. It exits with an error when
anything happened twice, so it can block a release in CI.

For your own agent the command has this shape (do not run it on stage, the two
files are yours to write, see [Writing a task file](writing-a-task.md)):

```bash
aftershock sweep my_task.json -- python3 my_agent.py
```

## If something goes wrong

| What you see | What to do |
|---|---|
| `aftershock: command not found` | The terminal is new. Run `source .venv/bin/activate` inside the project folder. |
| `could not read task ...` | You are not in the project folder. `cd aftershock`. |
| `could not start your agent: python` | Type `python3`. |
| Anything else | Show the README: the top of the page has the demo output, so you can keep talking. |
