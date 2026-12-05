# KCCP field report · KAIF 2.9 → 2.10-rc2

**Delivered upstream:** NOT YET

## 1. Run

- 2026-12-05, Windows, PowerShell, Node `v24.15.0`, Codex CLI `0.174.0-alpha.17`. Starting Git head `c85d891` on `main`, clean including untracked files. The [previous install report](KCCP_KAIF_2.9_INSTALL_REPORT.md) identifies the original 2.9 build as `3aa4b346ba3b` with 2.10 prerelease work.
- Source [`v2.10-rc2/dist` manifest](https://raw.githubusercontent.com/MikalaiKryvusha/KAIF/v2.10-rc2/dist/kaif-manifest.json) declared `2.10-rc2`, released `2026-12-05`, source tree `5d01587df9607f86ec92da693f15bbda4ba1447b8d8826ee3fcce12df3b1c2e1`. `Get-FileHash -Algorithm SHA256` matched both pins.

| Artifact | Observed SHA-256 |
| --- | --- |
| `KAIF-CORE.mjs` | `079abf1a039f50af8dd7c0aa23f7bd90d668b8d3923dd48c2082f6468cf087eb` |
| `KAIF-CORE-BUNDLE.md` | `6ad362cc98e7c73718a5989ad7f21e32d8063514bc1942e81daf36960839f9fb` |
| Original 2.9 baseline bundle | `bd4b0d9bc82447b70b020a2a783106401057600b75fd48f3603b31d88cc55b00` |
| Rehearsal receipt passed to the live run | `0666fd10398a6230fb16d0c25fefed35a080001a5a1ea20bf89f7f285239bff2` |

- Reproduce from `c85d891` by making a clean Git copy and copying the tracked working files as bytes. The two trees matched across 4,161 paths before update. Set `core.longpaths=true` in the copy. Download the target artifacts once from the manifest's directory and the baseline bundle and manifest from `d2f21274d3964d2d246bdc75d4e9f5b3e844e9af/dist` on the same origin. On Windows, copying the working bytes also keeps the outgoing core's receipt signature independent of checkout line-ending conversion.
- On the copy, run `node .kaif/kaif-core.mjs diff --source <dist> --baseline <baseline>`, then `node .kaif/kaif-core.mjs update --source <dist> --baseline <baseline>`. Preserve `.kaif/last-update.json` from that run. Rehearsal also went through adaptation and `update-verify`, exit 0.
- On the working tree, run `node .kaif/kaif-core.mjs update --source <same-dist> --baseline <same-baseline> --rehearsal <copy-receipt>`. The live log read the named receipt and applied one verdict. The two mechanical receipts matched except for the date. Both reported 19 files replaced, 3 modules merged in place, 53 files added, 45 kept and 64 files backed up. Both recorded `AGENT_GUIDE.md` as `baseFound 31 of 31, ceiling 4 → merged`. The working tree additionally reported that its existing ignored `AUTHOR_STYLOMETRY.md` already matched the release snapshot. The copy contained tracked files only.

## 2. Reproducible findings

1. **Misleading migration inventory.** The task produced by the outgoing 2.9 core prints `skills added: none; removed: autoloop, bug-research, …`. The release moves the canonical home from `.claude/skills/` to `.kaif/skills-canonical/`; the project retained all existing skills and gained `strict-code-review` for 38 canonical skills. Reproduce with the core-update route above and read `local-inventories` in `KAIF_UPDATE_TASK.md`. Before checkpointing `recheck`, run `node .kaif/kaif-core.mjs sync --baseline <baseline>` so the original Claude copies are still available as inputs to the migration. `sync` reported `6 file(s) merged` and `226` system skill copies written, with zero write failures. The old task omits the Codex wiring item too; explicit `wire-hooks --codex` added 16 registrations.
2. **Template guidance replaces real project fields in the rendered merge.** `merge-modules` proposes `| **Short name** | \`Krinik Custom CrossPoint\` |` and replaces the local harness and Git workflow with template instructions. Reproduce by reading the three `AGENT_GUIDE.md` module diffs. The merge kept `KCCP`, the build and harness commands, the Git policy and the original source preservation rule. It incorporated the new worktree check. The rehearsal verifier warned about the locally worded short name and original preservation rule; both were read back.
3. **The local contour fix now ships upstream.** The old update kept `.kaif/tools/contour/core.mjs` as a diverged file. The pinned release's scoped decision files and ownership check implement the protection in KCCP commit `b171cd6`. `node .kaif/tools/contour/review.mjs --selftest` passed 193 checks in the rehearsal and in the working tree. In the #199 cases, `a/compare.webp` and `b/compare.webp` kept separate answers and a collision refused the write before touching the document.
4. **The post-clean check loses its mirror inventory on the old-core route.** The same live tree reported `117 files + 194 agent artifacts present` before `update-verify` and `117 files + 4 agent artifacts present` after it. Reproduce by running `check` on both sides of self-clean and inspecting `.kaif/deploy-manifest.json` → `agents`; the persisted list has only the four pointers. Rebuilt the inventory from the 38 canonical skills and five configured agents and recorded the existing mirror hashes. Both trees then reported 194. On the copy, temporarily moving `.agents/skills/resume/SKILL.md` out of the way made `check` exit 1 with `MISSING or empty`; restoring it returned exit 0. The installed core still matches the release SHA-256.
5. **Codex trust distinguishes drive-letter case, and the nested CLI can inherit the outer thread ID.** After the owner enabled hooks, one `hooks/list` call with both workspace spellings returned 16 trusted registrations for `d:\work\ai_sandbox\KCCP` and 16 untrusted for `D:\work\ai_sandbox\KCCP`, with identical `currentHash` sets. A fresh CLI invocation with the trusted path and the inherited `CODEX_THREAD_ID` still returned 1 for `--alive`. Using the trusted path and omitting `CODEX_THREAD_ID` only from the child process environment gave the new thread its own ID and a live witness. The existing conversation also returned 1 after the owner's approval.

## 3. Preservation and verification

- Compared all original tracked files against their working bytes before the update. All 4,161 remained present. Actual changes stayed within the framework and its project adaptation records. The marker kept the project name, tracking, sphere, language, agent selection and contour settings. The creed, prayer and the KCCP identity, build and test-harness sections matched their initial bytes. Claude Code retained the existing hook groups and gained its one delivered `PreToolUse` entry. The existing firmware content and reader builds were outside this framework run.
- `KAIF_FRAMEWORK.md` now points to the neutral canon and records the current release alongside the original deployment. The 2.9 entry in `MASTER_PLAN.md` describes Phase 0 history. `stale-claims` returned 0.
- Live `node .kaif/kaif-core.mjs update-verify --baseline <baseline>` exited 0 and stamped `verifiedAt` as `2026-12-05T21:55:59+03:00`. It removed `KAIF_UPDATE_TASK.md` and `.kaif/install/`.
- Fresh Codex thread `01a24792-31b5-7ad0-ae03-24fe691b0dd9`, opened after `update-verify` with the trusted path and ordinary hook trust enforcement. Its actual command tool ran `node .kaif/hooks/context-window.mjs --alive` and exited 0 with `KAIF Codex hook observed in this thread at 2026-12-05T18:58:16.754Z`. The shell's `CODEX_THREAD_ID` matched the thread ID and KAIF wrote its per-thread event file. The [Codex hook contract](https://learn.chatgpt.com/docs/hooks) lists `session_id` among the common input fields.
- Release rules exercised in KCCP include review and synchronization from one canonical skills tree, additive hook registration with a separate live Codex witness, and explicit staging followed by a full porcelain worktree check. The new strict review skill is present for opt-in. Work-area registration and Kimi are outside this project's configuration. No firmware, simulator or reader test was run for this migration.

## 4. Upstream follow-up

- Teach an outgoing-core update task to hand off a known skill relocation before it forecasts removals, and gate mirror sync on completion of canonical migration.
- Rebuild the persisted `agents` inventory and hashes from the canonical tree during the final verification of an outgoing-core update.
- Render local identity and filled instruction slots as preserved fields when the only alternative is pristine template text.

## 5. Verdict

> VERIFIED WITH CAVEATS — The named rehearsal receipt matched the live mechanical pass. The original tracked paths, KCCP adaptations, marker, contour cases and framework gates were checked. Fresh Codex entry and the post-commit worktree are reported below from their own runs.

The live Codex witness is recorded in section 3. The final handoff checks the committed workspace with `git status --porcelain=v1 --untracked-files=all`.
