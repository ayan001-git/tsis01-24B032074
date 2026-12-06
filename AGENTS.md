# Repository agent instructions

Scope: static three-language portfolio, no accounts or backend. Source: `src/index.html`, `src/styles.css`, `src/content.js`, `src/app.js`. Documentation: `docs/`, `ai/`, `submission/`.
Safe commands: inspect source, `node --check src/app.js`, `node --check src/content.js`, `python docs/evidence/browser-test.py` (local browser harness), `git diff` and `git status`. Preview with `python -m http.server 8000 --directory src`.
Conventions: UTF-8, semantic HTML, native CSS, separate translation dictionary, textContent, language allowlist. Preserve the eight section markers, three language test IDs, localized metadata, accessible names, no horizontal overflow at 375px, privacy-safe content and graceful storage failure. Acceptance criteria are in `docs/requirements.csv`.
Do not publish secrets, school identifiers, private photos, addresses, passwords or account data. No destructive commands, unapproved network actions, dependencies, deployment or tag changes. Never invent test results, teacher checkpoints or AI transcripts. Human review and approval before release.
