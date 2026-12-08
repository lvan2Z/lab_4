# Benchmark

Измерение выполняется через `time.perf_counter()` по 5 независимым копиям входного массива.

| Size | Generator | Algorithm | Time (seconds) |
|---:|---|---|---:|
| 100 | random | bubble | 0.000401 |
| 100 | random | merge | 0.000137 |
| 100 | sorted | bubble | 0.000356 |
| 100 | sorted | merge | 0.000166 |
| 100 | reverse | bubble | 0.000775 |
| 100 | reverse | merge | 0.000142 |
| 100 | nearly_sorted | bubble | 0.000340 |
| 100 | nearly_sorted | merge | 0.000143 |
| 100 | duplicates | bubble | 0.000437 |
| 100 | duplicates | merge | 0.000135 |
| 1000 | random | bubble | 0.055194 |
| 1000 | random | merge | 0.001964 |
| 1000 | sorted | bubble | 0.030043 |
| 1000 | sorted | merge | 0.001622 |
| 1000 | reverse | bubble | 0.070044 |
| 1000 | reverse | merge | 0.001701 |
| 1000 | nearly_sorted | bubble | 0.037692 |
| 1000 | nearly_sorted | merge | 0.001730 |
| 1000 | duplicates | bubble | 0.051406 |
| 1000 | duplicates | merge | 0.001858 |
| 10000 | random | merge | 0.026570 |
| 10000 | sorted | merge | 0.016944 |
| 10000 | reverse | merge | 0.018102 |
| 10000 | nearly_sorted | merge | 0.024381 |
| 10000 | duplicates | merge | 0.031464 |

## Сравнение роста времени

- При росте размера со 100 до 1000 элементов bubble sort замедлился примерно в 137.8 раз.
- При росте размера со 100 до 1000 элементов merge sort замедлился примерно в 14.4 раз (ближе к n log n, чем к n²).
- При росте размера с 1000 до 10000 элементов merge sort замедлился примерно в 13.5 раз.

Для bubble sort замер на 10000 элементах не выполняется, поскольку для него это существенно более длительный квадратичный запуск.
