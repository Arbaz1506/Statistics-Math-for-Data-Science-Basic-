"""Simple runnable examples for basic statistics and regression.

Run with: python examples.py
"""
import math
import random

try:
    import numpy as np
except Exception:
    np = None

try:
    import matplotlib.pyplot as plt
except Exception:
    plt = None


def descriptive_examples():
    data = [2, 4, 6, 8, 10]
    mean = sum(data) / len(data)
    median = sorted(data)[len(data)//2]
    var = sum((x - mean) ** 2 for x in data) / (len(data) - 1)
    sd = math.sqrt(var)
    print("Data:", data)
    print("Mean:", mean)
    print("Median:", median)
    print("Sample variance:", var)
    print("Sample SD:", sd)


def sampling_example():
    # Show sample mean variability
    population = list(range(1, 101))  # 1..100
    means = []
    for _ in range(200):
        sample = random.sample(population, 10)
        means.append(sum(sample) / len(sample))
    print("Example: sampling means (first 5):", means[:5])
    if np is not None and plt is not None:
        plt.hist(means, bins=15)
        plt.title('Sampling distribution of the mean (n=10)')
        plt.show()


def simple_regression():
    # y = 2*x + noise
    x = list(range(10))
    y = [2 * xi + random.gauss(0, 1) for xi in x]
    print("x:", x)
    print("y (with noise):", y)
    # compute slope and intercept with basic formulas
    n = len(x)
    x_mean = sum(x) / n
    y_mean = sum(y) / n
    num = sum((xi - x_mean) * (yi - y_mean) for xi, yi in zip(x, y))
    den = sum((xi - x_mean) ** 2 for xi in x)
    slope = num / den
    intercept = y_mean - slope * x_mean
    print(f"Fitted line: y = {intercept:.3f} + {slope:.3f} * x")
    # simple R-squared
    ss_tot = sum((yi - y_mean) ** 2 for yi in y)
    ss_res = sum((yi - (intercept + slope * xi)) ** 2 for xi, yi in zip(x, y))
    r2 = 1 - ss_res / ss_tot
    print("R-squared:", r2)
    if plt is not None:
        plt.scatter(x, y)
        xs = [min(x), max(x)]
        ys = [intercept + slope * xi for xi in xs]
        plt.plot(xs, ys, color='red')
        plt.title('Simple linear regression')
        plt.show()


if __name__ == '__main__':
    print('--- Descriptive examples ---')
    descriptive_examples()
    print('\n--- Sampling example ---')
    sampling_example()
    print('\n--- Simple regression example ---')
    simple_regression()
