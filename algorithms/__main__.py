from algorithms.benchmark.runner import run_benchmark
from algorithms.benchmark.markdown_report import write_markdown


if __name__ == "__main__":
    rows = run_benchmark()
    write_markdown(rows, "benchmark.md")
