# How the readings were made

So anyone can repeat them.

1. Start Ollama and pull the model (`gemma3` for 4B, `gemma3:12b` for 12B).
2. Run one sweep per setup on the demo task:

```bash
for mode in plain memory careful memory+careful; do
  m=0; c=0
  case $mode in *memory*) m=1;; esac
  case $mode in *careful*) c=1;; esac
  AFTERSHOCK_MODEL=gemma3:12b AFTERSHOCK_MEMORY=$m AFTERSHOCK_CAREFUL=$c \
    aftershock sweep aftershock/demo/invoice.json --timeout 300 \
    --json readings/gemma3-12b-${mode/+/-}.json \
    -- python3 aftershock/demo/agents/llm.py
done
```

The agent asks the model with temperature 0 and a fixed seed, so a rerun on
the same machine should give the same answers. Different hardware or Ollama
versions can still change a few results.

Each setup ran once. Treat a difference of one or two tests between models as
noise, and the repeated mistakes as the finding.
