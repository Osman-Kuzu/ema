# ema

A raw series jumps on one outlier. ema is an exponential moving average with a fixed alpha.

Field: Mathematics.

## Run

```
python ema.py
```

## Output from this machine

```
[1.0, 2.0, 3.5]
```

## Test

```
python -m unittest test_ema.py
```

Those tests passed before this commit.

## Limits

- Standard library only.
- No model weights and no network calls.
- Later items in ROADMAP.md are not implemented.

