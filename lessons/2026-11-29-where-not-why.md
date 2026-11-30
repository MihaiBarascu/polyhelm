# 2026-11-29 Models are right about where to look and wrong about why
- Task: find why some pages were never cached
- Setup: the same question to Gemini, ChatGPT and Perplexity, then measurement (response headers, a build without a database)
- Baseline: trusting the most confident answer
- Evidence: only ChatGPT ranked the caching area first, but it blamed the wrong mechanism; Gemini missed it and proposed a wrong fix; measurement found the real cause; Perplexity could only call it "plausible"; runs: 1
- Failure / limit: no model could confirm undocumented runtime behaviour; only measurement could
- Status: hypothesis (1 case), consistent with the second-opinion rule
