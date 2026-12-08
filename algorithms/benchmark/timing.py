import time


def benchmark(function, values, repeats=5):
    timings = []
    for _ in range(repeats):
        data = values.copy()
        start = time.perf_counter()
        function(data)
        timings.append(time.perf_counter() - start)
    return sum(timings) / len(timings)
