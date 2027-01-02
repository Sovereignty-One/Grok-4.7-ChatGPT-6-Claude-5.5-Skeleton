import unittest
from benchmark_result_validator import BenchmarkValidationError, compute_passed, validate_benchmark

def record(metrics, thresholds, directions, passed):
    return {"metrics":metrics,"acceptance_thresholds":thresholds,"metric_directions":directions,"passed":passed}

class BenchmarkResultValidatorTests(unittest.TestCase):
    def test_lower_is_better_boundary_passes(self):
        self.assertTrue(validate_benchmark(record({"wer":0.08},{"wer":0.08},{"wer":"lower_is_better"},True)))
    def test_lower_is_better_above_threshold_fails(self):
        self.assertFalse(validate_benchmark(record({"wer":0.09},{"wer":0.08},{"wer":"lower_is_better"},False)))
    def test_higher_is_better_boundary_passes(self):
        self.assertTrue(validate_benchmark(record({"score":0.90},{"score":0.90},{"score":"higher_is_better"},True)))
    def test_all_metrics_must_pass(self):
        item = record({"wer":0.07,"score":0.82},{"wer":0.08,"score":0.85},{"wer":"lower_is_better","score":"higher_is_better"},False)
        self.assertFalse(validate_benchmark(item))
    def test_rejects_false_documentary_claim(self):
        item = record({"wer":0.12},{"wer":0.08},{"wer":"lower_is_better"},True)
        with self.assertRaises(BenchmarkValidationError): validate_benchmark(item)
    def test_rejects_missing_threshold(self):
        with self.assertRaises(BenchmarkValidationError):
            compute_passed(record({"wer":0.07},{},{"wer":"lower_is_better"},True))
    def test_rejects_non_finite_metric(self):
        with self.assertRaises(BenchmarkValidationError):
            compute_passed(record({"wer":float("nan")},{"wer":0.08},{"wer":"lower_is_better"},False))

if __name__ == "__main__": unittest.main()
