"""ema

A raw series jumps on one outlier. ema is an exponential moving average with a fixed alpha.

Standard library only. No network calls.
"""
import sys

def ema(xs, alpha):
    if not xs or not 0 < alpha <= 1:
        raise ValueError("domain")
    out = [float(xs[0])]
    for x in xs[1:]:
        out.append(alpha * x + (1 - alpha) * out[-1])
    return out


def alpha_from_halflife(half_life):
    if half_life <= 0:
        raise ValueError("half_life")
    return 1 - 0.5 ** (1 / half_life)


def main():
    if len(sys.argv) > 1:
        try:
            alpha = float(sys.argv[1])
            xs = [float(a) for a in sys.argv[2:]]
            print(ema(xs, alpha))
        except (ValueError, IndexError):
            sys.stderr.write("usage: python ema.py ALPHA NUMBER ...\n")
            raise SystemExit(2)
        return

    print(ema([1.0, 3.0, 5.0], 0.5))



if __name__ == "__main__":
    main()
