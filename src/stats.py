"""Interval estimators used throughout the analysis.

All functions take integer event counts and denominators and return point
estimates with two-sided 95% intervals. No external dependencies.
"""
import math

Z = 1.96


def wilson(k, n, z=Z):
    """Wilson score interval for a single proportion. Returns (p, lo, hi)."""
    if n == 0:
        return (float("nan"), float("nan"), float("nan"))
    p = k / n
    d = 1 + z * z / n
    centre = (p + z * z / (2 * n)) / d
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return p, centre - half, centre + half


def risk_difference(k1, n1, k2, n2):
    """Difference of two proportions (p1 - p2) with Newcombe's hybrid-score
    interval. Returns (rd, lo, hi) on the proportion scale."""
    p1, l1, u1 = wilson(k1, n1)
    p2, l2, u2 = wilson(k2, n2)
    d = p1 - p2
    lo = d - math.sqrt((p1 - l1) ** 2 + (u2 - p2) ** 2)
    hi = d + math.sqrt((u1 - p1) ** 2 + (p2 - l2) ** 2)
    return d, lo, hi


def risk_ratio(k1, n1, k2, n2, z=Z):
    """Ratio of two proportions (p1 / p2) with the Katz log interval.
    Returns (rr, lo, hi)."""
    p1, p2 = k1 / n1, k2 / n2
    rr = p1 / p2
    se = math.sqrt((1 - p1) / k1 + (1 - p2) / k2)
    return rr, rr * math.exp(-z * se), rr * math.exp(z * se)


def poisson_rate(k, person_time, per=100000, z=Z):
    """Crude rate per `per` population with a normal-approximation Poisson
    interval. Returns (rate, lo, hi)."""
    rate = k / person_time * per
    se = math.sqrt(k) / person_time * per
    return rate, rate - z * se, rate + z * se
