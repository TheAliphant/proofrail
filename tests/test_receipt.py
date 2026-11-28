import unittest
from proofrail.receipt import create_receipt, verify_receipt, canonical_json, sha256_bytes

class ReceiptTests(unittest.TestCase):
    def test_round_trip(self):
        r = create_receipt(job_id="job-1", worker="agent:test", artifact_hash="sha256:abc", qa_status="PASS")
        ok, errors = verify_receipt(r)
        self.assertTrue(ok, errors)

    def test_tamper_detection(self):
        r = create_receipt(job_id="job-1", worker="agent:test", artifact_hash="sha256:abc", qa_status="PASS")
        r["job_id"] = "job-2"
        ok, errors = verify_receipt(r)
        self.assertFalse(ok)
        self.assertIn("receipt_hash_mismatch", errors)

    def test_missing_created_at_even_with_recomputed_hash(self):
        r = create_receipt(job_id="job-1", worker="agent:test", artifact_hash="sha256:abc", qa_status="PASS")
        del r["created_at"]
        r["receipt_hash"] = sha256_bytes(canonical_json({k: v for k, v in r.items() if k != "receipt_hash"}))
        self.assertEqual(verify_receipt(r), (False, ["missing_created_at"]))

    def test_invalid_created_at_even_with_recomputed_hash(self):
        for value, error in [(None, "missing_created_at"), ("", "missing_created_at"), (123, "invalid_created_at")]:
            with self.subTest(value=value):
                r = create_receipt(job_id="job-1", worker="agent:test", artifact_hash="sha256:abc", qa_status="PASS")
                r["created_at"] = value
                r["receipt_hash"] = sha256_bytes(canonical_json({k: v for k, v in r.items() if k != "receipt_hash"}))
                self.assertEqual(verify_receipt(r), (False, [error]))

if __name__ == "__main__": unittest.main()
