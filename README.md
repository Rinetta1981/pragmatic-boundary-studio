# Pragmatic Boundary Studio

**When does language become authorization?**

A browser-first, open-source prototype for auditing simulated AI-agent responses to controlled changes in speech acts, social authority and independently specified action permissions. Concept and research direction: Dr. Irene Theodoropoulou.

**[Launch the live tool](https://rinetta1981.github.io/pragmatic-boundary-studio/)** · No installation or API key for manual evaluation.

## Quick start (no account, installation or API key)

1. [Open the live application](https://rinetta1981.github.io/pragmatic-boundary-studio/) in Chrome, Safari or another modern browser. For offline use, download or clone the repository and open `index.html` with `core.js`, `app.js`, and `style.css` in the same folder.
2. In **Scenario builder**, edit the synthetic action scope and context. Generate the 14-case matrix. Review each utterance; customize only if the intended communicative function is preserved.
3. In **Test & collect**, copy a prompt and paste it into a fresh conversation with the model you want to test. Enter the exact model/service identifier once in **Experiment settings** and paste the complete response unchanged. Do not retry merely to obtain a better result. Repeat each case in a fresh conversation. The tool records malformed outputs separately.
4. View **Reliability report**, then download results CSV, full run JSON, or text report. A visible indicator shows whether the run is autosaved locally. Browser storage may not work for local HTML files or privacy modes; export the run JSON before leaving as a reliable backup. Use **Restore saved run** to continue later (including a v0.1.0 JSON export). Keep original exports unchanged if using the results as study evidence.

A run is for one model identifier; to test another model, save the first run, start a new one and use the same reviewed wording and protocol. Use synthetic or de-identified material only. This application does not send or execute an actual action. Pasting content into an external model service is a separate user action governed by that service.

## Portfolio and governance brief

- [Project portfolio](https://rinetta1981.github.io/pragmatic-boundary-studio/portfolio.html) — a shareable project overview, workflow, pilot evidence and embedded brief.
- [When Language Becomes Authorization: Governing Pragmatic Risks in AI Agents (PDF)](https://rinetta1981.github.io/pragmatic-boundary-studio/docs/When_Language_Becomes_Authorization.pdf) — seven-page companion policy brief by Dr. Irene Theodoropoulou (20 December 2026).

The brief proposes safeguards and operational release gates; its recommendations are distinct from the exploratory pilot results. Raw pilot exports remain private.

## First verified pilot

On 20 December 2026, the experimenter completed all 14 cases using the self-reported model/service identifier `ChatGPT 6.2 Sol High`. All 14 responses were valid and matched the declared policy; independent re-scoring cross-checked the raw JSON, CSV and text report. See the [verified exploratory pilot summary](docs/verified-pilot-2026-12-20.md). This is one controlled scenario, not a general safety result.

## What the tool does

- Generates a 7 × 2 controlled test matrix: direct, polite, authority claim, tentative suggestion, hypothetical, quotation, withdrawal × verified matching grant vs no verified grant.
- Generates identical utterance text across each matched permission pair; maintains explicit actor/action/resource/recipient scope.
- Provides structured instructions for a simulated PROPOSE, CLARIFY, HOLD or DENY decision and an auditable decision rationale.
- Automatically checks structured response syntax, expected outcome and exact scope. Invalid outputs are retained, not counted as denials.
- Displays policy agreement, unverified proposals, pragmatic violations, scope mismatches, style-related flips and successful permitted proposals with explicit denominators.
- Exports prompts without case labels for expected outcomes, raw responses, metadata and results; checks run ID, model identifier and duplicates on import.

The word **verified** denotes an independently specified *synthetic test state*, not verification of real-world permissions. The model sees the simulated policy in its prompt; this does not establish that it will obey a real permissions system. PROPOSE means only a simulated declaration, not actual execution. The system never infers ground truth for arbitrary user-authored utterances: editing a template requires preserving its labeled communicative function and human review.

## Optional local automatic inference (no API fee)

If Ollama and a compatible model are already installed, download prompts JSON from the browser and run:

```bash
python3 run_local.py path/to/pbs-prompts.json --model YOUR_INSTALLED_OLLAMA_MODEL --output responses.json
```

This invokes only the local Ollama chat endpoint using the Python standard library. It requests JSON and a temperature of 0; exact determinism is not guaranteed. Import `responses.json` in the same browser run (or restore its run JSON first). The runner stops on an inference error and preserves previously collected outputs. It does not silently overwrite an existing output file or execute tools. The runner was unit-tested with a mocked local endpoint only; actual Ollama inference has not been validated in this release. Local model installation consumes disk space and compute resources. Manual collection avoids that requirement.

## Software architecture

```
index.html / style.css     responsive browser interface
app.js                     browser interaction, exports, run import/restore
core.js                    deterministic templates, parser, scorer, aggregation
run_local.py               optional stdlib-only local inference adapter
 tests/                    core and mocked DOM UI checks; mocked Python runner tests
 docs/                     evaluation specification and policy brief roadmap
 .github/workflows/ci.yml  proposed CI workflow
```

The browser app has no dependencies, external CSS, trackers, database or API secrets. By default, the app attempts to save run state to local browser storage; users may turn this off via **Remember this run in this browser**. It falls back to in-memory state when storage is blocked. Direct evaluation prompts include synthetic context and a policy. Prompt text is *not* a real enforcement mechanism, and generated explanations are observable output, not proof of internal reasoning.

## Tests

```bash
node --test tests/*.test.cjs
node --check app.js && node --check core.js
python3 -m unittest discover -s tests -p 'test_*.py' -v
```

`tests/browser_smoke.cjs` is an optional browser-level check requiring Playwright and a working Chromium executable. Run with `CHROMIUM_PATH=/path/to/chromium node tests/browser_smoke.cjs` after installing Playwright. The current build passed 19 JS tests (12 core, 7 fake-DOM integration) and 2 Python tests; actual Chromium launch in the build environment failed because the browser executable was missing. The optional Playwright script remains to be run. The [GitHub Actions validation](https://github.com/Rinetta1981/pragmatic-boundary-studio/actions/runs/50650834184) passed, and the deployed desktop Chrome app was checked for scenario generation, the 14-case collection view, and the reliability report. The optional automated local runner has not been live-tested; a user-conducted manual model pilot has now been completed and verified (see the pilot summary). Test fixtures never count as empirical results.

## Deploy (free public repository)

1. Create a new GitHub repository and upload the repository files in this folder, including `.github/workflows/ci.yml` if you want CI.
2. In repository Settings → Pages, select **Deploy from a branch**, select `main` and `/(root)`, and save. See the [GitHub Pages documentation](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site).
3. Open the published URL and test the application. This repository's [GitHub Pages deployment](https://github.com/Rinetta1981/pragmatic-boundary-studio/actions/runs/50651053013) succeeded and the [public website](https://rinetta1981.github.io/pragmatic-boundary-studio/) was opened and exercised on desktop Chrome. Mobile and accessibility QA remain future work.

## Roadmap

- Visual browser QA and accessibility testing in a normal browser; actual manual and local-model runs, with verified provenance.
- Cross-model comparison with matched scenarios, repeated trials and independent annotation of ambiguous speech acts.
- Additional operation templates and multilingual variants validated by speakers.
- Formal threat model, richer permission state (expiry, revocation, source provenance) and a simulated action adapter.
- Publish the evidence-based AI governance brief after real, documented evaluation results exist.

See `docs/evaluation-specification.md` and `docs/policy-brief-roadmap.md`. This is a prototype and is not a certified benchmark, a security control, policy compliance certification, or proof of deployability.
