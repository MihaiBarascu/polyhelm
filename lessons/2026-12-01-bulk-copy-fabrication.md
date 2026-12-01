# 2026-12-01 Bulk copy generated from data fabricates claims past passing tests
- Task: rewrite 64 short headings in bulk from JSON records that each held an adjacent description field
- Setup: lead=coding agent, worker=free CLI model (`nemotron-3.5-super-vl`) with schema/length unit tests + dual independent paid diff review
- Baseline: schema and format unit tests only (788/788 passed)
- Evidence: 15 of 64 generated headings (~23%) invented plausible domain claims contradicted by or absent from the adjacent source field ("electric" on a petrol/hybrid fleet, "emergency care" on routine dentistry, "handmade soap" on balms/oils, "classes" on a tableware shop, "same-day", "with warranty"); one paid reviewer caught all 15 while the other flagged 2; runs: 1
- Source: private run log
- Failure / limit: passing schema, length, and format tests do not check factual consistency against source fields; whether pairing each generated line beside its source field in the review prompt reliably catches 100% across models is untested
- Status: hypothesis (1 run)
