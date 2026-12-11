# ema

Exponential moving average with a fixed alpha. The first sample is the seed. After that, `y = alpha * x + (1 - alpha) * y_prev`.

```python
import ema

ema.ema([1.0, 3.0, 5.0], 0.5)  # [1.0, 2.0, 3.5]
```

`python ema.py` prints:

```
[1.0, 2.0, 3.5]
```

## What it does

`alpha` has to sit in `(0, 1]`. `0` is rejected because the series would freeze on the first sample. `1` is allowed and just copies the input. A flat series stays flat: `ema([1, 1, 1], 0.5)` is `[1, 1, 1]`. A step from `0` to `10` at `alpha=0.5` lands on `5`.

An empty series or a bad alpha raises `ValueError`.

## Run the tests

```
python -m unittest test_ema.py
```

## Limits

Alpha is a constant you pass in. There is no half-life helper and no bias correction for the early samples. Both are unchecked in `ROADMAP.md`. Standard library only.

MIT.
## Arguments

```
python ema.py 0.5 1 3 5
```

```
[1.0, 2.0, 3.5]
```

The first number is alpha. The rest are the samples. No arguments still prints the example above.

`alpha_from_halflife(1)` is `0.5`. A half-life of one sample means the previous value is weighted the same as the new one.
