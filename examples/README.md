# Examples

| File | What it shows |
|---|---|
| `curl_agent.sh` | An agent in plain shell with curl. It sends idempotency keys and passes every crash test. |
| `two-customers.json` | A harder task: two customers, six actions that should each happen once. |
| `github/aftershock.yml` | A GitHub workflow to copy: a quick sweep on every pull request, a two-fault sweep every night. |
| `two_customers_agent.py` | A safe agent for that task. It passes all 32 crash tests. |

Run the shell agent:

```bash
aftershock sweep aftershock/demo/invoice.json -- sh examples/curl_agent.sh
```
