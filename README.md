# One Packet, One Genius Upgrade

A make.fun bounty entry: one sentence (at most 180 characters) naming
the single best real-world upgrade that turns instant noodles into a
restaurant-grade bowl.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

This writes the sentence plus a trailing newline to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`), reads it back, and
validates that it is a single line within the character limit. The
output is deterministic.

## License

MIT, see `LICENSE`.
