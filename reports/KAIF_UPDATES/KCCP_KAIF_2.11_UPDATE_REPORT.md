# KCCP field report · KAIF 2.10 → 2.11

**Delivered upstream:** https://github.com/MikalaiKryvusha/KAIF/issues/230

## 1. Chronology

- Started from `4fdd38a` with an empty index and 15 pre-existing modified or untracked paths. Pinned the stable [v2.11 release](https://github.com/MikalaiKryvusha/KAIF/releases/tag/v2.11) and the v2.10 baseline. All six downloaded assets for each version matched their GitHub digests. Both manifests' core and bundle hash pairs matched.
- The v2.11 bundle SHA-256 is `e2488821f0caafd32d09c390697c917d9b977f257e9f5b8c9aba7f1f970950d7`. The shipped and installed core SHA-256 is `8f2dab6d15591f72e23faf10b1f92526372558101649e11481971552d8754707`. The deployed source build is `0f17a58cd57c`.
- The same pinned bytes drove an isolated rehearsal and the live update. The rehearsal receipt was supplied via `--rehearsal`. Both runs reported 12 files replaced, 22 modules merged, 5 files added and 105 files retained. `AGENT_GUIDE.md` resolved to `baseFound 31 of 31, ceiling 4 → merged` in both runs. The live log recorded a backup of 118 files.
- Reconciled the three canonical loop files from the task. The daytime and nighttime entries now route to the common loop. KCCP's existing pre-build review, agent-run testing and named staging with staged-diff review are explicit in that loop. `sync` recorded 248 mirror writes and zero failures.

## 2. Migration friction

- **Policy carryover, low severity.** The inherited `<TEST_HARNESS>` value produced “device check on the X4 Pro is the owner's” in the common loop. Reproduced by rendering the v2.11 loop in the KCCP deployment. Reconciliation took one shared-loop edit, a checklist and reference correction, a manifest fill correction and a mirror sync. KCCP's existing П2 rule assigns verification to the agent. A scan of the active guidance, fill and mirror paths found zero occurrences after the correction.
- **Inherited configuration advisory.** The Codex app server returned 18 trusted registrations on the lowercase drive path and 18 untrusted on the uppercase path. Both returned zero hook errors. The project hooks file remained byte-identical across the update.
- **Inherited hygiene advisories.** Manifest verification still prints “AGENT_GUIDE.md ~ 40k tokens” and names the undelivered 2.10-rc2 field report. The catalog-wide run-report linter found five findings in two pre-existing firmware reports. Linting the new run report in isolation returned zero findings.

## 3. What was exercised

- Tested the installed hook event commands for Codex test reminders, Claude Code hourly refresh and `resume` cancellation. Exercised primary and named voice phrases in dry runs. The Codex app server loaded the project defaults and discovered both new skills. The KCCP run report is `testcases/reports/2026-12-10_kaif_211_update.md`.
- Audible playback, an overnight recovery after a real disconnection, the firmware test stack and an end-to-end Kimi Code run were outside this verification.

## 4. Wishes for the next version

- No new framework defect identified within the observed cases.

## 5. Final state and independent verdict

- The marker records stable 2.11 with the previous project identity, agent targets, origin and contour settings. The manifest, stale-claim scan and closing-gate forecast passed. Claude Code retained all 16 hook registrations. Codex retained its 18 project registrations and loaded the new Sol, high reasoning and single-subagent defaults.
- The deployment applies the common autonomous workflow, honors explicit `resume` cancellation and retains the project context thresholds. The canonical skill references are in English for the agent, with Russian trigger aliases.

VERIFIED WITH CAVEATS

> “A verified proxy is not an observation of the thing itself.” (AGENT_GUIDE.md)

- Release provenance. All six downloaded assets matched the exact `dist/` bytes at the local upstream `v2.11` tag (`2c09b7c94997`). The pinned core and bundle hashes matched, including the installed core. Rehearsal and live receipts matched except for source and timestamp. Their core digest matched the pre-update core at `4fdd38a`.
- Preservation. The preflight inventory of 4,256 tracked files had no missing files. Fourteen of 15 pre-existing dirty or untracked paths were byte-identical. Reversing only the scoped П6 edit reproduced the fifteenth, `HOUSE_RULES.md`, byte for byte. The П6-only patch passed `git apply --cached --check`.
- Local policy. The corrected shared loop and its mirrors order independent review before the build, keep testing with the agent, and use named staging, a staged-diff check and separate Git actions. EXP-0035 records the same testing boundary: “readiness = the agent's own test pass with its report”.
- Verification. `check` accepted 123 files and 204 agent artifacts. The test-debt and 193 contour self-checks passed. Direct events reproduced the Codex debt lifecycle, Claude timer cutoff and resume cancellation. The two dry runs produced the expected voice introductions. Codex found both new skills and loaded the project subagent settings.
- Caveats. Codex reported 18 trusted project hooks at lowercase `d:` and 18 untrusted at uppercase `D:`. The observed functional scope was hook events, CLI dry runs and live Codex metadata. Audible playback, autonomous recovery after disconnect and firmware execution were outside that scope.

## Verification receipt

- `update-verify --baseline <v2.10 assets>` exited 0 at `2026-12-10T18:07:39+03:00`, removed the update task and installer directory, and stamped `.kaif/last-update.json`. The budget gate then passed.
- The verifier flagged the two rewritten lines in the shared loop. The testing line now follows KCCP's existing pre-build review and test ownership. The commit line names each intended path and checks the staged diff. Both local adaptations were covered by the independent verdict above.
