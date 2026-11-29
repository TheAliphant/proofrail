# Receipt spec v0.1

Required fields: `version`, `job_id`, `worker`, `artifact_hash`, `qa_status`, `created_at`, `receipt_hash`.

Optional fields: `provider`, `buyer`, `task_hash`, `submission_ref`, `payment`, `metadata`.

`receipt_hash` is SHA-256 over canonical JSON of every field except `receipt_hash` itself. Canonical JSON uses lexicographically sorted keys, UTF-8, no insignificant whitespace.

`payment` is adapter-defined but SHOULD include `network`, `asset`, `amount`, `transaction_ref` and `verification_status` when available.

A verifier MUST fail if the receipt hash differs. Network-specific verification is additive: a valid core receipt does not by itself prove an external payment occurred.

`created_at` must be present as a non-empty string. The core verifier checks this structural requirement, not the truth of the timestamp. A recomputable digest is not a signature or proof of the worker identity; an independent trusted reference or authentication mechanism is required for provenance.

A receipt must be a JSON object. Non-object inputs and non-string or unrecognized QA status values are rejected by the core verifier as structured validation failures.
