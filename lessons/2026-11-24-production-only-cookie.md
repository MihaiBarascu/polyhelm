# 2026-11-24 A change that only breaks in production passes every test
- Task: hardening session cookies in a web app built by a coding worker
- Setup: worker changed a cookie name to a stricter browser prefix; unit and integration tests ran without the production configuration
- Baseline: the same tests before the change
- Evidence: all tests stayed green; reading the framework's own code showed the new prefix would have stopped its admin language and theme cookies from being read in production. Caught before merge by the lead reading the library. runs: 1
- Source: private run log, 24 Nov 2026
- Failure / limit: tests did not run with production settings (secure cookies, production environment flag)
- Status: hypothesis; recorded as a known limit in `skills/second-opinion/SKILL.md`
