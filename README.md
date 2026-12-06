Interval v2.0 — backend pilot, not production ready.
1. Run backend.sql in existing Supabase SQL Editor.
2. Serve this directory with python3 -m http.server 8004.
3. Open http://localhost:8004 and complete both sessions. Check interval_v2_trials in Table Editor. Export CSV there; nested payload is JSON. Never export recovery codes.
4. Test refresh, offline final save and recovery on another browser. Do not recruit yet.
Limitations: public registration RPC is not rate limited; recovery code is a bearer credential. No enforced delay between sessions. SQL has not been executed against live Supabase. Browser integration untested. Local data remains in browser. Existing v1.3 pilot data is not migrated.

Version 2.1: explicit session selection, existing v2.0 database and browser storage retained. If backend.sql already ran successfully, no SQL migration is required. Session 2 requires an existing participant and six saved first-session tasks. The 1–3 day interval is advisory only.

3.0 RC: run python3 -m http.server 8006; open http://localhost:8006/test.html for isolated mock diagnostics. No synthetic data is uploaded. The mock tests do not verify real SQL or trusted keyboard events. Export interval_v2_trials CSV from Supabase and run python3 export.py trials.csv dataset. Do not publish test.html, test.mjs, export.py, backend.sql or README.md; publish only index.html, style.css, app.mjs, backend.mjs, config.mjs, recorder.mjs. No SQL change required from 2.1. Live database and full participant pilot remain required.

3.1 RC: updated copy stimuli with digits and punctuation; fixed task now mixes words, digits and symbols. Keep this version unchanged across both sessions; exclude older pilot data from the final dataset. No SQL change.
