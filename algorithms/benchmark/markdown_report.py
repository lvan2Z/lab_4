from collections.abc import Iterable
from pathlib import Path
from typing import Any


def write_markdown(rows: Iterable[dict[str, Any]], path: str | Path) -> None:
    rows = list(rows)
    with open(path, "w", encoding="utf-8") as file:
        file.write("# Benchmark\n\n")
        file.write(
            "Измерение выполняется через `time.perf_counter()` "
            "по 5 независимым копиям входного массива.\n\n"
        )
        file.write("| Size | Generator | Algorithm | Time (seconds) |\n")
        file.write("|---:|---|---|---:|\n")
        for row in rows:
            file.write(
                f"| {row['size']} | {row['generator']} | {row['algorithm']} "
                f"| {row['seconds']:.6f} |\n"
            )

        file.write("\n## Сравнение роста времени\n\n")
        random_rows = {
            (row["algorithm"], row["size"]): row["seconds"]
            for row in rows
            if row["generator"] == "random"
        }

        bubble_100 = random_rows.get(("bubble", 100))
        bubble_1000 = random_rows.get(("bubble", 1000))
        merge_100 = random_rows.get(("merge", 100))
        merge_1000 = random_rows.get(("merge", 1000))
        merge_10000 = random_rows.get(("merge", 10000))

        if bubble_100 and bubble_1000:
            file.write(
                f"- При росте размера со 100 до 1000 элементов bubble sort "
                f"замедлился примерно в {bubble_1000 / bubble_100:.1f} раз "
                "(ожидается рост порядка квадратичной сложности).\n"
            )
        if merge_100 and merge_1000:
            file.write(
                f"- При росте размера со 100 до 1000 элементов merge sort "
                f"замедлился примерно в {merge_1000 / merge_100:.1f} раз "
                "(это ближе к n log n, чем к n²).\n"
            )
        if merge_1000 and merge_10000:
            file.write(
                f"- При росте размера с 1000 до 10000 элементов merge sort "
                f"замедлился примерно в {merge_10000 / merge_1000:.1f} раз.\n"
            )

        file.write(
            "\nДля bubble sort замер на 10000 элементах не выполняется, "
            "поскольку для него это существенно более длительный квадратичный запуск.\n"
        )
