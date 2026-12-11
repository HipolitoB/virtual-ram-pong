# virtual-ram-pong

## About

`virtual-ram-pong` is a Pong simulation constrained to a 256-byte virtual RAM buffer, exposing live memory addresses for ball coordinates, paddle positions, and score state.

## Features

- **256-Byte Memory Map:** Packs full game state into fixed byte offsets inside a simulated RAM array.
- **Collision & Scoring Tests:** Verified by unit tests and GitHub Actions CI.

## How to Use

### Run Tests

```bash
python -m unittest discover -s tests -v
```
