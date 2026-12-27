# Review r3: sk-04s.11 at 09ffca3d

The Important finding is fixed. `review_covers_start` computes the tried paths only for the try-it stage, and review keeps base behaviour (`tried=None`). The only caller passes `current`. A new test shows a review still covers the publish head after a base merge that changes a build path. Gate receipts stay uncarried, with a test. All eight gates pass at 09ffca3d.

Verdict: pass.
