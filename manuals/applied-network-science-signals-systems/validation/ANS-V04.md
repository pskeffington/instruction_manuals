# ANS-V04 — aviation literature and teaching pass

Date: 2026-11-30
Baseline: 0580602

## Work completed

- Added a 19-chapter teaching crosswalk with outcomes, source anchors, and synthetic/authorized exercise directions.
- Added OpenSky architecture/history, OpenSky API documentation, U.S. annual CFR sections 91.225 and 91.227, and Chung–Staab reception-model records to the aviation register.
- Reconciled the ADS-B reception-probability paper against its publisher-hosted full text: authors are Muhammad Fazlur Rahman, Joost Ellerbroek, and Jacco Hoekstra; the journal issue is labeled 2024 and the article was published in October 2025. The existing AV004 record retains its ID and now has corrected author/date metadata. A duplicate record was removed.
- Added bounded source-to-claim mappings for the OpenSky network architecture, study-specific reception results, the reception-probability method, and U.S. regulatory scope. No equation is promoted to verified.
- Expanded the structural validator to enforce source ID format, cross-register uniqueness, chapter membership, and claim/equation references.

## Evidence and limits

The OpenSky original paper and 2025 reception paper were checked at full-text level. The publisher states that the reception study uses update-interval distributions, restricts its analysis to sensors with circular coverage, and reports a lower RMSE than its cited Chung model while describing remaining unmodeled interdependencies. The 2014 OpenSky paper's deployment figures are historical, not current coverage claims. The 2026 U.S. annual CFR text was checked at the relevant sections; it is not a global rule.

This pass did not independently reproduce the reception model, verify all standards editions, inspect every equation, audit every legacy matrix row, or establish legal guidance for jurisdictions beyond the cited U.S. CFR. The validator is structural and does not verify scientific correctness or external links.

## Validation

Structural validation and git diff --check passed before commit. Detailed source metadata, equation checks, and standards-edition verification remain open gates in ANS-V01.
