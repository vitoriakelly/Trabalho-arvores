import csv
import glob
import os


INPUT_FILES = [
    "../results/resultados_BST_all_all.csv",
    "../results/resultados_AVL_all_all.csv",
    "../results/resultados_LLRB_random_*.csv",
    "../results/resultados_LLRB_ascending_*.csv",
    "../results/resultados_LLRB_descending_*.csv",
]

OUTPUT_FILE = "../results/resultados.csv"


def main():
    rows = []

    for pattern in INPUT_FILES:
        for file_path in sorted(glob.glob(pattern)):
            with open(file_path, "r") as file:
                reader = csv.DictReader(file)

                for row in reader:
                    rows.append(row)

    if not rows:
        print("Nenhum resultado encontrado.")
        return

    os.makedirs("../results", exist_ok=True)

    with open(OUTPUT_FILE, "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)

    print(f"Arquivo consolidado salvo em: {OUTPUT_FILE}")
    print(f"Total de linhas: {len(rows)}")


if __name__ == "__main__":
    main()