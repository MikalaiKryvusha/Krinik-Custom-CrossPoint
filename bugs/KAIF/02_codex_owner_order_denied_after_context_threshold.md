# Codex context hook blocks a fresh owner order

kaif-fp: .kaif/hooks/codex-context.mjs#PreToolUse :: owner-order-denied-after-context-threshold :: v2.11
**Delivered upstream:** https://github.com/MikalaiKryvusha/KAIF/issues/234
**Version:** KAIF 2.11 · **Runtime:** Codex on Windows · **Status:** fixed locally and verified by event replay

## Description

A local context-window gate denied a bounded action that the owner explicitly ordered after the gate had started a handover. The same gate denied the subsequent request to inspect its implementation and search for a duplicate issue. A completed handover restored tool access. It should not be necessary to close and reopen the conversation to finish a fresh, authorized action.

## Steps to reproduce

1. Let a Codex session reach the handover threshold, and begin the handover.
2. Before it is saved, send a new direct user message to finish a bounded task in this turn.
3. Use a normal tool for that task. In the field case, this was copying an already-built, verified firmware image to a connected reader's SD card.

## Expected result

The fresh owner order takes precedence over KAIF's local context warning for that turn. Synthetic notices do not grant this exception. Platform permissions, an actual compaction failure, and an explicit owner stop still apply.

## Actual result

`UserPromptSubmit` removed `handover-start.json`. `PreToolUse` then denied the authorized copy at 87% with “the measured window requires handover.” The command made no writes. After saving the handover, the same authorized task was completed and the card was safely ejected.

## Fix and verification

Carry the real owner's continuation through that turn in the context hook's existing per-thread state. Resume the local handover requirement after the turn. Replay real hook events against a synthetic context transcript at 87% and 92%.

**Local remediation:** `codex-context.mjs` stores the continuation in `last-event.json`. Blank and synthetic prompts cannot grant it, starting a handover ends it, and Stop clears it while keeping the handover pending. `node .kaif/hooks/test-codex-owner-order.mjs` reproduced the denial before the change and passed afterwards at 87% and 92%, including the explicit Stop and automatic-compaction boundaries.

**Dedup:** local `bugs/KAIF` search and `gh issue list --repo MikalaiKryvusha/KAIF --state all --search 'Codex context handover owner'`. Issue #233 is the opposite case, a stop before saving a required handover, rather than a fresh owner order denied by `PreToolUse`.
