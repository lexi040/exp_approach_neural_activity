import csv
import matplotlib.pyplot as plt

def compute_k(filepath):
    """compute memory scores from xpd """
    counts = {}
    with open(filepath, encoding = "utf-8") as f:
        rows = csv.DictReader(line for line in f if not line.startswith("#"))
        for row in rows:
            if row["block"] != "main" or row["response"] == "none":
                continue
            key = int(row["experiment"]), int(row["set_size"])
            if key not in counts:
                counts[key] = {"same": [0, 0], "different": [0, 0]}
            c = counts[key][row["trial_type"]]
            c[0] += row["response"] == "different"
            c[1] += 1

        results = {}
        for (experiment, set_size), c in sorted(counts.items()):
            hits, n_different = c["different"]
            false_alarms, n_same = c["same"]
            if n_different and n_same:  # both are needed to compute K
                results[experiment, set_size] = set_size * (hits / n_different - false_alarms / n_same)
    return results

names = ["lexi", "bipin", "ena", "garance"]

for name in names:
    print(name)
    for (experiment, set_size), k in compute_k(f"data/{name}.xpd").items():
        print(f"  Experiment {experiment}, set size {set_size}: K = {k:.2f}")

names = ["lexi", "bipin", "ena", "garance"]
results = {name: compute_k(f"data/{name}.xpd") for name in names}

fig, axes = plt.subplots(1, 3, figsize=(12, 4), sharey=True)

for experiment, ax in zip([1, 2, 3], axes):
    for name, ks in results.items():
        set_sizes = [s for (e, s) in ks if e == experiment]
        values = [ks[experiment, s] for s in set_sizes]
        ax.plot(set_sizes, values, marker="o", label=name)

    ax.set_title(f"Experiment {experiment}")
    ax.set_xlabel("Set size")
    ax.set_xticks(sorted({s for ks in results.values() for (e, s) in ks if e == experiment}))

axes[0].set_ylabel("K")
axes[0].legend()
fig.tight_layout()
fig.savefig("k_by_set_size.png", dpi=150)
plt.show()