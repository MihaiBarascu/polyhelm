---
name: chat-apps-full-power
description: Get the most out of the chat apps the user already pays for or uses free (Gemini, ChatGPT, Perplexity, Grok and similar) - which one to ask for what, which features to switch on (uploads, long context, canvas, deep research, thinking), and how an agent can drive them in the user's own browser. Use when a task needs visual critique, a long-context audit, sourced research, an independent review or a copy check that a chat app does better than the agent's own model.
license: MIT
---

# Chat apps at full power

The chat apps on your subscriptions have features your agent's model lacks (big uploads, deep research, a different provider), and some are free.
They do little on their own unless you **switch on their features** and give each one the job it is best at.

## Who to ask for what

Tiers below; dated model names are in the Polyhelm snapshots (https://github.com/MihaiBarascu/polyhelm/tree/main/snapshots).

| App type | Best at | Weak at | Switch on |
|---|---|---|---|
| Long-context multimodal (Gemini-class) | judging screenshots and video with timestamps, persona walks ("act as a first-time customer"), scoring against a rubric, first-pass audit of a large code bundle | root causes, facts without sources, its own patches | the strongest model and highest thinking level in the picker; file uploads; canvas for long patches or copy; deep research for questions needing many sources |
| Independent reasoner (ChatGPT-class) | second audit of a plan or a pasted patch, "what did the other model miss", spotting missing safeguards | long answers can drop; free plans limit uploads | thinking mode; paste text when uploads are capped |
| Sourced researcher (Perplexity-class) | standards, prices, competitors, checking other models' claims with links | taste, code, undocumented behaviour | the strongest unlocked model; ask for sources on every claim |
| Blunt critic (Grok-class) | "does this read human?", tone checks on live public pages, tie-break votes | proposes copy that breaks facts | give it the live URL; always filter its rewrites through another model |

## Getting the most out of each

- **Uploads and long context:** send code as one text bundle with `=====path=====` headers and line numbers, and ask for
  `path:line` citations. Send screenshots at phone and desktop width, and short videos for flow critique. If a bundle may
  be truncated, ask the model to name the last file it saw and treat findings past it as unverified.
- **Canvas** (or the app's document mode): for patches across several files and long rewrites, so the answer is not
  cut off.
- **Video:** a long-context model can critique a short screen recording with timestamps (pacing, captions, unclear
  steps).
- **Dropped answers:** long answers on free plans sometimes stop with a connection error; ask again once.
- **Copy in context:** judge headlines and buttons with a screenshot of the real page attached; bare strings miss layout
  and tone.
- **Deep research:** for market or standards questions; check its key claims with the sourced researcher.
- **One chat per topic, named,** so context carries over between rounds. Copy answers with the app's Copy button into a
  file, and check the file starts with the answer you expect: another session may share the clipboard.
- Say in your report which model and thinking level you used.

## Letting an agent drive the browser

**Check the terms first.** Many chat services' terms prohibit automated access or programmatic extraction of output.
Let an agent drive a chat app only on your own account, only where its terms allow it, never at scale and never to
resell output. Otherwise, or when unsure, you submit and copy by hand; the agent prepares the files and reads what you
paste.

Where it is allowed, the agent can use your already-signed-in browser:

- A DevTools-protocol browser tool (for example `chrome-devtools-mcp --autoConnect`) works better than one that types
  key by key: it fills text fields in one step and uploads files by path. It needs the browser's remote debugging
  switched on, and the agent picks up a newly added tool only after it restarts.
- Some chat boxes ignore a programmatic fill (rich-text editors): click the box and type instead, then submit.
- Uploading images can open a preview lightbox/dialog that swallows clicks on the Send button: close any open dialog before submitting.
- Downscaled contact sheets can hide small 14 px lines from a visual model; cross-check "missing element" claims against the live page text with a second app.
- Upload tools often accept only files inside the agent's workspace: copy the files there first.
- **A browser extension for your agent** (for example Claude in Chrome) is the other route and needs no remote
  debugging setup. It works in its own tab group in your browser. Its limits, seen in practice: typing long text key
  by key can drop characters, so set the field's value in one step (a form-fill action) and read it back before sending.
  Some sites' save or submit buttons do not react to it, so press those yourself. Site permissions are granted per site
  in the extension. Use it when the DevTools route is not set up or is down.
- **Only one agent drives the browser at a time.** Two agents on the same browser fight over tabs, whichever tool each
  one uses.
- Never let an agent type passwords; sign in yourself.
