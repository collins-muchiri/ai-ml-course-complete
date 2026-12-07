"""Unit tests for the HTTP benchmark helper."""

import unittest

from benchmark_http import percentile, run_benchmark


class PercentileTests(unittest.TestCase):
    def test_empty_values_return_none(self) -> None:
        self.assertIsNone(percentile([], 0.95))

    def test_single_value_is_returned(self) -> None:
        self.assertEqual(percentile([8.0], 0.50), 8.0)

    def test_interpolates_between_values(self) -> None:
        self.assertEqual(percentile([0.0, 10.0], 0.50), 5.0)

    def test_rejects_invalid_quantile(self) -> None:
        with self.assertRaises(ValueError):
            percentile([1.0, 2.0], 1.2)


class ValidationTests(unittest.TestCase):
    def test_rejects_invalid_request_count(self) -> None:
        with self.assertRaises(ValueError):
            run_benchmark("http://localhost", {}, request_count=0)

    def test_rejects_invalid_concurrency(self) -> None:
        with self.assertRaises(ValueError):
            run_benchmark("http://localhost", {}, concurrency=0)

    def test_rejects_invalid_timeout(self) -> None:
        with self.assertRaises(ValueError):
            run_benchmark("http://localhost", {}, timeout=0)


if __name__ == "__main__":
    unittest.main()
