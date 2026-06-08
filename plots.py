import argparse
import csv
import os
from collections import defaultdict

import matplotlib.pyplot as plt


def read_results(file_path):
    rows = []

    with open(file_path, "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            row["n"] = int(row["n"])

            for key in row:
                if key not in ["tree", "scenario", "n"]:
                    row[key] = float(row[key])

            rows.append(row)

    return rows


def plot_metric(rows, metric, ylabel, filename):
    os.makedirs("../graphs", exist_ok=True)

    scenarios = sorted(set(row["scenario"] for row in rows))

    for scenario in scenarios:
        plt.figure()

        has_data = False

        for tree in ["BST", "AVL", "LLRB"]:
            data = [
                row for row in rows
                if row["scenario"] == scenario and row["tree"] == tree
            ]

            if not data:
                continue

            has_data = True

            data.sort(key=lambda x: x["n"])

            x = [row["n"] for row in data]
            y = [row[metric] for row in data]

            plt.plot(x, y, marker="o", label=tree)

        if not has_data:
            plt.close()
            continue

        plt.xlabel("Tamanho da instancia (n)")
        plt.ylabel(ylabel)
        plt.title(f"{ylabel} - {scenario}")
        plt.legend()
        plt.grid(True)

        output = f"../graphs/{filename}_{scenario}.png"
        plt.savefig(output, dpi=300, bbox_inches="tight")
        plt.close()

        print(f"Grafico salvo: {output}")


def main():
    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--input",
        default="../results/resultados.csv",
        help="Caminho do arquivo CSV de entrada"
    )

    args = parser.parse_args()

    rows = read_results(args.input)

    plot_metric(
        rows,
        "insert_mean",
        "Tempo medio de insercao (s)",
        "tempo_insercao"
    )

    plot_metric(
        rows,
        "search_mean",
        "Tempo medio de busca (s)",
        "tempo_busca"
    )

    plot_metric(
        rows,
        "remove_mean",
        "Tempo medio de remocao (s)",
        "tempo_remocao"
    )

    plot_metric(
        rows,
        "rotations_mean",
        "Numero medio de rotacoes",
        "rotacoes"
    )

    plot_metric(
        rows,
        "final_height_mean",
        "Altura final media",
        "altura_final"
    )

    plot_metric(
        rows,
        "max_height_observed_mean",
        "Altura maxima observada media",
        "altura_maxima"
    )

    plot_metric(
        rows,
        "color_flips_mean",
        "Numero medio de trocas de cor",
        "trocas_de_cor"
    )


if __name__ == "__main__":
    main()