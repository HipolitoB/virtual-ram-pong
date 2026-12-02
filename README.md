# virtual-ram-pong

Pong engine whose entire mutable game state (ball coordinates, signed velocities, paddle positions, scores, tick counter, and status flags) is stored directly inside a **256-byte Virtual RAM** array (`0x10..0x19`) with live hex-dump inspection.

## Run & Test
```bash
python -m vrampong.game
python -m unittest discover -s tests -v
```
