# 2026-12-29 Fix what two critics both name, then rescore the same sheet

- **Task:** clarity of three pages for a non-technical buyer.
- **Setup:** lead=Opus 5.6; critics=GPT-6.3 Astra (high) and Gemini 4 Neon High, the same prompt and the same sheet (desktop beside phone).
- **Baseline:** the same critics on the same pages before the fixes.
- **Evidence:** the assistant page went from 4 to 6/7 (Neon) and 5/6 to 6/7 (Astra), one round, about 25 minutes. Both named the same button on the create form without seeing each other's answer; it was removed. A finding only one named ("no prices on the right" on a page that shows them) was wrong. Runs: 1 round, 3 pages.
- **Failure / limit:** a command-line reviewer hangs for minutes when its standard input stays open: always give it `</dev/null`. Eight parallel capture workers waited 28 s a page for link prefetches: measuring one page took a minute and made the rest about ten times faster.
- **Status:** hypothesis
