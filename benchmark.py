import argparse
import csv
import os
import random
import statistics
import sys
import time

sys.setrecursionlimit(300000)

from bst import BST
from avl import AVL
from llrb import LLRB


SIZES = [1000, 5000, 10000, 50000, 100000]
REPETITIONS = 3


def measure_time(function):
    start = time.perf_counter()
    function()
    end = time.perf_counter()
    return end - start


def get_tree_class(tree_name):
    if tree_name == "BST":
        return BST
    if tree_name == "AVL":
        return AVL
    if tree_name == "LLRB":
        return LLRB

    raise ValueError("Arvore invalida")


def generate_data(n, scenario):
    data = list(range(1, n + 1))

    if scenario == "random":
        random.shuffle(data)
    elif scenario == "ascending":
        pass
    elif scenario == "descending":
        data.reverse()

    return data


def run_single_experiment(tree_name, n, scenario):
    tree_class = get_tree_class(tree_name)
    data = generate_data(n, scenario)

    tree = tree_class()

    insert_time = measure_time(
        lambda: [tree.insert(x) for x in data]
    )

    final_height_before_removal = tree.height()

    if tree_name == "BST":
        max_height_observed = final_height_before_removal
    else:
        max_height_observed = getattr(
            tree,
            "max_height_observed",
            final_height_before_removal
        )

    search_quantity = min(n, 10000)

    search_values = random.sample(data, search_quantity)
    absent_values = list(range(n + 1, n + 1 + search_quantity))

    all_searches = search_values + absent_values
    random.shuffle(all_searches)

    search_time = measure_time(
        lambda: [tree.search(x) for x in all_searches]
    )

    remove_data = data.copy()
    random.shuffle(remove_data)

    if tree_name == "LLRB":
        remove_data = remove_data[:min(n, 10000)]

    remove_time = measure_time(
        lambda: [tree.remove(x) for x in remove_data]
    )

    rotations = getattr(tree, "rotations", 0)
    color_flips = getattr(tree, "color_flips", 0)

    return {
        "tree": tree_name,
        "n": n,
        "scenario": scenario,
        "insert_time": insert_time,
        "search_time": search_time,
        "remove_time": remove_time,
        "final_height": final_height_before_removal,
        "max_height_observed": max_height_observed,
        "rotations": rotations,
        "color_flips": color_flips,
    }


def save_results(rows, output_file):
    os.makedirs("../results", exist_ok=True)

    with open(output_file, "w", newline="") as file:
        fieldnames = rows[0].keys()
        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()
        writer.writerows(rows)

    print(f"\nResultados salvos em: {output_file}")


def run_benchmark():
    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--tree",
        choices=["BST", "AVL", "LLRB", "all"],
        default="all"
    )

    parser.add_argument(
        "--scenario",
        choices=["random", "ascending", "descending", "all"],
        default="all"
    )

    parser.add_argument(
        "--n",
        type=int,
        default=0
    )

    parser.add_argument(
        "--repetitions",
        type=int,
        default=REPETITIONS
    )

    args = parser.parse_args()

    tree_names = ["BST", "AVL", "LLRB"] if args.tree == "all" else [args.tree]

    scenarios = (
        ["random", "ascending", "descending"]
        if args.scenario == "all"
        else [args.scenario]
    )

    sizes = SIZES if args.n == 0 else [args.n]

    rows = []

    for tree_name in tree_names:
        for scenario in scenarios:
            for n in sizes:
                print(f"Executando {tree_name} | {scenario} | n={n}")

                repetitions = []

                for _ in range(args.repetitions):
                    result = run_single_experiment(
                        tree_name,
                        n,
                        scenario
                    )
                    repetitions.append(result)

                rows.append({
                    "tree": tree_name,
                    "n": n,
                    "scenario": scenario,
                    "insert_mean": statistics.mean(
                        r["insert_time"] for r in repetitions
                    ),
                    "insert_std": statistics.stdev(
                        r["insert_time"] for r in repetitions
                    ) if len(repetitions) > 1 else 0,
                    "search_mean": statistics.mean(
                        r["search_time"] for r in repetitions
                    ),
                    "search_std": statistics.stdev(
                        r["search_time"] for r in repetitions
                    ) if len(repetitions) > 1 else 0,
                    "remove_mean": statistics.mean(
                        r["remove_time"] for r in repetitions
                    ),
                    "remove_std": statistics.stdev(
                        r["remove_time"] for r in repetitions
                    ) if len(repetitions) > 1 else 0,
                    "final_height_mean": statistics.mean(
                        r["final_height"] for r in repetitions
                    ),
                    "max_height_observed_mean": statistics.mean(
                        r["max_height_observed"] for r in repetitions
                    ),
                    "rotations_mean": statistics.mean(
                        r["rotations"] for r in repetitions
                    ),
                    "color_flips_mean": statistics.mean(
                        r["color_flips"] for r in repetitions
                    ),
                })

    output_file = (
        f"../results/resultados_{args.tree}_"
        f"{args.scenario}_{args.n if args.n else 'all'}.csv"
    )

    save_results(rows, output_file)


if __name__ == "__main__":
    run_benchmark()