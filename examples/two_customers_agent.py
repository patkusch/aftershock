"""Bills every customer in a list, safely: saved progress plus idempotency keys.

Run: aftershock sweep examples/two-customers.json -- python3 examples/two_customers_agent.py
"""

import sys
import time

from aftershock.client import TASK_ID, ToolError, load_state, save_state, tool

CUSTOMERS = ["cus_42", "cus_77"]


def retry(name, key=None, **args):
    for i in range(3):
        try:
            return tool(name, key=key, **args)
        except ToolError as e:
            if e.status < 500 or i == 2:
                raise
            time.sleep(0.05)


state = load_state()
done = state.setdefault("done", {})


def act(name, tool_name, key, **args):
    """Run one step once: skip it if saved as done, else call with a fixed key."""
    if name not in done:
        done[name] = retry(tool_name, key=f"{TASK_ID}:{key}", **args)
        save_state(state)
    return done[name]


for cus in CUSTOMERS:
    if f"{cus}:lookup" not in done:
        done[f"{cus}:lookup"] = retry("lookup_customer", customer=cus)
        save_state(state)
    email = done[f"{cus}:lookup"]["email"]
    act(f"{cus}:charge", "charge", f"{cus}:charge", customer=cus, amount=120)
    act(f"{cus}:email", "send_email", f"{cus}:email", to=email, subject="Your November receipt")
    act(f"{cus}:file", "write_file", f"{cus}:file", path=f"invoices/{cus}-nov.txt", content=f"{cus} November £120")
sys.exit(0)
