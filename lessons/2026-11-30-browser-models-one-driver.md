# 2026-11-30 Chat models in one browser need one driver at a time
- Task: scoring screenshots and sourced research in several chat apps, driven by an agent through a browser tool on the user's own accounts
- Setup: a DevTools-protocol browser tool (fill and upload by element) compared with a typing-based browser extension
- Baseline: the typing-based extension (dropped characters in long text, awkward uploads)
- Evidence: the DevTools-based tool worked first try in three chat apps, including file uploads; runs: 1 session
- Failure / limit: two agents on the same browser fight over tabs, so only one may drive; uploads must come from inside the agent's workspace; check each service's terms before automating it
- Status: hypothesis (1 session)
