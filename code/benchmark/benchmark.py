import time
import random
import matplotlib.pyplot as plt


def run_benchmark(funcs, sizes, order="shuffled", repeats=3):
    """Time sorting functions on lists of each size in sizes.

    order is "shuffled", "sorted" (best case for insertion sort) or "reversed"
    (worst case). Every function sorts its own copy of the same list, and the
    result is the average of `repeats` runs, in seconds: {label: {n: time}}.
    """
    results = {label: {n: 0 for n in sizes} for label in funcs}
    for n in sizes:
        for _ in range(repeats):
            vals = list(range(n))
            if order == "shuffled":
                random.shuffle(vals)
            elif order == "reversed":
                vals.reverse()
            for label, func in funcs.items():
                v = vals[:]
                start = time.perf_counter()
                func(v)
                results[label][n] += (time.perf_counter() - start) / repeats
    return results


def run_search_benchmark(funcs, sizes, searches=1000, repeats=3):
    """Time searches on sorted lists [0, 1, ..., n-1], one list for each n in sizes.

    Each function is called as func(arr, target) for `searches` targets spread
    evenly through the list, and the result is the average time per search, in
    seconds: {label: {n: time}}. One search can be too quick to time on its own,
    so many are averaged. Each size is timed `repeats` times and the fastest run
    is kept: other programs on the computer can only slow a run down.
    """
    results = {label: {} for label in funcs}
    for n in sizes:
        arr = list(range(n))
        targets = [(2 * i + 1) * n // (2 * searches) for i in range(searches)]
        for label, func in funcs.items():
            runs = []
            for _ in range(repeats):
                start = time.perf_counter()
                for t in targets:
                    func(arr, t)
                runs.append((time.perf_counter() - start) / searches)
            results[label][n] = min(runs)
    return results


def plot_results(results, title = "", left="loglog"):
    """Two plots of {label: {n: time}}: on the left, log scales (left="loglog") or a
    log scale on the x-axis only (left="semilogx", where O(log n) is a straight
    line); on the right, ordinary axes."""

    figure, axes = plt.subplots(1, 2, figsize=(12, 5))
    
    # a different hollow marker and line style for each line, so lines that lie
    # on top of each other can still be told apart
    styles = ['o-', 's--', '^:', 'D-.', 'v-', 'x--']

    for i, k in enumerate(results):
        axes[0].plot(list(results[k].keys()), list(results[k].values()),
                     styles[i % len(styles)], label=k, markersize=8, markerfacecolor='none')
    if left == "semilogx":
        axes[0].set_xscale("log", base=2)
        axes[0].set_title("log scale on the x-axis")
    else:
        axes[0].set_xscale("log")
        axes[0].set_yscale("log")
        axes[0].set_title("log-log scale")
    axes[0].set_xlabel("Number of elements (n)")
    axes[0].set_ylabel("Time (seconds)")
    axes[0].grid(True, which="both", linestyle="--", alpha=0.4)
    #axes[0].legend()

    for i, k in enumerate(results):
        axes[1].plot(list(results[k].keys()), list(results[k].values()),
                     styles[i % len(styles)], label=k, markersize=8, markerfacecolor='none')
    axes[1].set_xlabel("Number of elements (n)")
    axes[1].set_ylabel("Time (seconds)")
    #axes[1].set_title("Benchmarks")
    axes[1].grid(True, which="both", linestyle="--", alpha=0.4)
    axes[1].legend(bbox_to_anchor=(1.05, 1), loc='upper left')

    figure.suptitle(title)
    figure.tight_layout()
    #plt.savefig(OUTPUT_PLOT, dpi=200)
    plt.show()

