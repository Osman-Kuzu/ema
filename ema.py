"""ema

A raw series jumps on one outlier. ema is an exponential moving average with a fixed alpha.

Standard library only. No network calls.
"""
def ema(xs, alpha):
    if not xs or not 0 < alpha <= 1:
        raise ValueError("domain")
    out = [float(xs[0])]
    for x in xs[1:]:
        out.append(alpha * x + (1 - alpha) * out[-1])
    return out

def main():
    print(ema([1.0, 3.0, 5.0], 0.5))


if __name__ == "__main__":
    main()
