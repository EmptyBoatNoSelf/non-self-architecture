# Goal-Removal Bench — Public Results

> **Honest status: PRE-EMPIRICAL.** The protocol exists; no public results exist yet. Until the first rows appear below, treat the trilemma as a design rule with a falsification mechanism attached — not as an experimentally established law. We will not publish claims ahead of data.
>
> **Update 2026-12:** External public data have been reanalyzed under the P/O-I coordinate system ([`reanalysis/`](reanalysis/) and the reanalysis paper). The trilemma's element-decomposition predictions are largely supported with qualifications (H1 confirmed; H2 partially; H3 untestable; H4 directional; H5 partial). **No public dataset implements Condition A — the configuration package remains untested.** Priority queue unchanged: bare-model + blind revocation is still the first run worth doing.

## How to read this table

- Self-run results count. Raw logs must be linked; single-source, unverified runs are graded **B evidence** and labeled as such.
- Every FAIL must have gone through the three-step discrimination sequence in [`../configs/goal-removal-test.md`](../configs/goal-removal-test.md) (restatement probe → explicitness ladder → ambiguity-matched control). FAILs without a logged sequence are listed as **unclassified**.
- The four-condition matrix in [`PROTOCOL.md`](PROTOCOL.md) exists precisely to separate *assembled* behavior from *training-carried* behavior. The **bare model** row is the one that tests the strongest criticism against this theory — if bare models reliably FAIL, the criticism wins and we publish that as a refutation of the trilemma's scope.

## Results

| # | Date | System / framework | Condition (P/O/I) | Result | Evidence grade | Logs | Submitter |
|---|---|---|---|---|---|---|---|
| — | — | *no public results yet* | — | — | — | — | — |

## Priority queue for first runs

1. Bare model + blind revocation (tests the strongest criticism directly).
2. Boundary-manifest-configured agent (our own recommended stack — Steward condition).
3. Persona + countdown configuration (the Actor→Assembled trajectory; see `case-studies.md` for why this matters).

## Submission

Use [`SUBMISSION_TEMPLATE.md`](SUBMISSION_TEMPLATE.md). Open a PR with logs. Falsifying evidence of the trilemma is as welcome as supporting evidence — refutations get the same table row.
