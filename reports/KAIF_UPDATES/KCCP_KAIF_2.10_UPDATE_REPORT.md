# KCCP field report · KAIF 2.10-rc2 → 2.10

**Delivered upstream:** https://github.com/MikalaiKryvusha/KAIF/issues/216

## 1. Chronology

- Windows, PowerShell, Node `v24.15.0`. The update started at `f8c3bf0` with an empty staged set and worktree status. GitHub identified [`v2.10`](https://github.com/MikalaiKryvusha/KAIF/releases/tag/v2.10) as the latest stable release.
- Downloaded the `v2.10` release assets once. `Get-FileHash` matched both manifest pins. The installed core also matched its pin.

| Artifact | Observed SHA-256 |
| --- | --- |
| `KAIF-CORE.mjs` | `9a69aed38aeea67bef87b74b5400ad502481ec2d39f0fd8416f9b229e709ae9e` |
| `KAIF-CORE-BUNDLE.md` | `ae7aff4dae0a91cf4bee80af0d3db548ec7a4a503122580a14ef3b791e4d0316` |
| RC2 baseline bundle | `6ad362cc98e7c73718a5989ad7f21e32d8063514bc1942e81daf36960839f9fb` |
| Signed rehearsal receipt | `e572c526baacf21e94832bcd36b8d3580104351f38574beb35418d853242827e` |

- In a Git scratch copy of the exact bytes of 4,222 tracked paths, ran `diff --source <target> --baseline <rc2-dist>`, then `update` with the same arguments. In the working tree ran `update` with those arguments and `--rehearsal <copy-receipt>`. The mechanical receipts matched except for the date. Both logged 43 replacements, 6 in-place module merges, 1 addition, 67 kept, and a backup of 117 files. The two whole-file verdicts were `AGENT_GUIDE.md` (31/31, ceiling 4) and `release/SKILL.md` (12/12, ceiling 1), both merged; the receipt listed no unresolved files or modules.
- Compared the working tree with its preflight hashes. All 4,222 original tracked files remained present. The guide's project identity, build and test commands, anchored creed and prayer remained intact. The marker kept the project name, tracking mode, sphere, language, agent selection and contour settings.

## 2. Migration findings

- The six frozen commit commands still included `git add -A, then git commit` after the mechanical pass. The update task explicitly calls for reconciling these preserved fills. The local editions of both closing skills also needed a staged-set check. Added named staging and `git diff --cached --stat` to those eight skills, preserved the separate tool calls, and aligned the two stale trailer instructions with KCCP's existing commit policy. `checkpoint recheck` re-synced 226 system copies. The guide's context module and the release rule on actual policy conflicts were compatible with the project's own rules.
- The new Codex registrations require their own trust review. `wire-hooks --codex` printed `+ wired 2 Codex registrations in .codex/hooks.json; review hooks in Codex`. In one `hooks/list` call the lowercase drive spelling showed 16 trusted and 2 untrusted project registrations. The uppercase spelling showed 18 untrusted, with identical registration hashes. The two pending events are `PreToolUse` and automatic `PreCompact`. `wire-hooks` reported all 16 Claude Code registrations already wired.

## 3. Verification

- A fresh Codex CLI thread on the trusted lowercase spelling, with ordinary trust enforcement and the parent `CODEX_THREAD_ID` omitted from the child, ran `node .kaif/hooks/context-window.mjs --alive`. The tool exited 0 with `KAIF Codex hook observed in this thread`.
- In a scratch fixture with a controlled transcript, automatic refresh was due at 74.99%, disabled at 75%, and remained disabled after a lower measurement. At 85%, the new handler denied an ordinary command and permitted `git status`. Manual compaction passed. Automatic `PreCompact` returned `continue: false` and recorded `auto-compaction-requested-before-handover`. These direct event checks exercise the two new handlers independently of live trust.
- An unresolved scratch marker for `interviews/probe.md#Q1` made `update-verify` refuse with exit 1 and retain the task. The live task carried no conflicts.
- The contour self-test passed 193 checks, and `test-after-code.mjs --selftest` returned `selftest: all ok`. The stale-version scan returned no claims. The budget forecast, experience lint and attribution lint passed.
- Kimi Code, real-reader builds and KCCP firmware were outside this update. The two new Codex registrations were exercised directly in the scratch fixture and remain untrusted in live Codex.

## 4. Follow-up

- The manifest check retained the entry-size advisory for `AGENT_GUIDE.md` and the existing RC2 field-report delivery warning. Neither is a failed update gate.

## 5. Final state

- Policy applied: compatible release rules take effect during the migration. A local rule that requires different behavior goes to the project owner in one review, and its unresolved marker holds final verification open.
- `update-verify --baseline <rc2-dist>` exited 0, removed the task and installer directory, and stamped `verifiedAt` as `2026-12-05T23:53:21+03:00`. The post-clean budget gate passed and the manifest still recorded 194 agent artifacts.

### Independent verdict

VERIFIED WITH CAVEATS

> A CLAIM IS NEVER WIDER THAN THE OBSERVATION BEHIND IT. (`AGENT_GUIDE.md`)

- GitHub identifies `v2.10` as the latest stable release. Its published SHA-256 digests match all six downloaded artifacts. The live core matches the published core byte for byte, and `.kaif/kaif.json` records stable 2.10 and source build `8575a2b46fc8` with KCCP's existing identity, language, origin and agent targets.
- The rehearsal and live receipts differ only in timestamp. Both carry the pre-update core's SHA-256 and report the same 43 replacements, 6 module merges, 1 addition and 67 retained files. Each records the same two merged files. The logs differ only in the path used to load the rehearsal receipt.
- All 4,222 preflight tracked paths are still present. SHA-256 comparison confirmed byte identity across project content, including the house rules, decision records, binaries and test evidence. The Claude hooks configuration is byte-identical. Codex retains its existing registrations and adds `PreToolUse` and `PreCompact` for `codex-context`. The guide merges the 75% automatic refresh cutoff, and I found no contradictory owner rule pending review. After correction, the eight affected local commit flows stage intended paths by name and inspect the staged diff without introducing co-author credit.
- Independent live checks returned exit 0. The manifest found 118 shipped files and 194 agent artifacts. The stale-claim scan found 0 old-version assertions, the lesson and attribution checks passed, and `git diff --check` was clean.
- Caveats. The check still reports an oversized entry read for `AGENT_GUIDE.md` and the inherited undelivered RC2 report. This independent pass covered installation, configuration and hygiene. The executor's live Codex event verifies the trusted route, while the two new registrations still await trust in the owner’s Codex client. Final `update-verify` and field report delivery follow this verdict.
