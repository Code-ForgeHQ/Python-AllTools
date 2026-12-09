from python_alltools.performance import benchmark


def test_benchmark_collects_requested_samples():
    result = benchmark(sum, [1, 2, 3], iterations=4, warmups=1)
    assert result.iterations == 4
    assert result.warmups == 1
    assert result.minimum_ms >= 0
    assert result.minimum_ms <= result.median_ms <= result.maximum_ms
