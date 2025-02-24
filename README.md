# replay-shield

Small **replay defense** helpers for agent/tool APIs: remember recently seen request IDs with a TTL so accidental double-posts do not drain wallets or rotate secrets twice.

Pairs nicely with request signingâ€”this layer focuses on stateful dedupe for demos and guarded prototypes.

## Signals

Use stable request IDs derived from signaturesÃ¢â‚¬â€not predictable counters.

## Install

```bash
pip install -e ".[dev]"
pytest -q
```

## Safety

Pair replay guards with authenticated channelsÃ¢â‚¬â€this layer only deduplicates identifier submissions.

