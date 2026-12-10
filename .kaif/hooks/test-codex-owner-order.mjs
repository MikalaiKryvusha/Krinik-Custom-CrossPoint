// Replay Codex events against the live context hook without modifying any real thread state.
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { mkdirSync, mkdtempSync, rmSync, writeFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { join } from 'node:path';

const hook = fileURLToPath(new URL('./codex-context.mjs', import.meta.url));
const scratch = fileURLToPath(new URL('../../.tmp/', import.meta.url));
mkdirSync(scratch, { recursive: true });
for (const used of [870, 920]) {
  const root = mkdtempSync(join(scratch, 'kaif-owner-order-'));
  assert(root.startsWith(scratch));
  const id = '168e11ba-9675-466c-8eca-ab98d0373793';
  const transcript = join(root, 'events.jsonl');
  try {
    mkdirSync(join(root, '.kaif'));
    writeFileSync(join(root, '.kaif', 'kaif.json'), '{}');
    writeFileSync(transcript, [
      { type: 'session_meta', payload: { id, cwd: root } },
      { type: 'event_msg', payload: { type: 'token_count', info: {
        last_token_usage: { total_tokens: used }, model_context_window: 1000,
      } } },
    ].map(row => JSON.stringify(row) + '\n').join(''));

    const run = (event, data = {}) => {
      const input = JSON.stringify({ hook_event_name: event, session_id: id, cwd: root, transcript_path: transcript, ...data });
      const output = execFileSync(process.execPath, [hook], {
        cwd: root, input, encoding: 'utf8', env: { ...process.env, CODEX_THREAD_ID: id },
      }).trim();
      return output ? JSON.parse(output) : {};
    };
    const beforeCopy = () => run('PreToolUse', { tool_name: 'exec_command', tool_input: { command: 'Copy-Item firmware.bin F:/card/' } });
    const denied = () => assert.equal(beforeCopy().hookSpecificOutput?.permissionDecision, 'deny');

    run('PostToolUse');
    denied();
    run('UserPromptSubmit', { prompt: '<task-notification>Work finished</task-notification>' });
    denied();
    run('UserPromptSubmit', { prompt: 'Copy the verified firmware to the reader now.' });
    assert.deepEqual(beforeCopy(), {});
    run('PostToolUse');
    assert.deepEqual(beforeCopy(), {});
    assert.equal(run('Stop').decision, 'block');
    denied();

    for (const prompt of [undefined, '  ', '<task-notification>Done</task-notification>',
      '<system-reminder>Continue</system-reminder>', '<agent-message>Done</agent-message>']) {
      run('UserPromptSubmit', { prompt: 'Finish the book transfer now.' });
      assert.deepEqual(beforeCopy(), {});
      run('UserPromptSubmit', { prompt });
      denied();
    }

    run('UserPromptSubmit', { prompt: 'Finish the book transfer now.' });
    assert.deepEqual(beforeCopy(), {});
    execFileSync(process.execPath, [hook, '--begin-handoff'], { cwd: root, env: { ...process.env, CODEX_THREAD_ID: id } });
    if (used >= 900) denied();

    run('UserPromptSubmit', { prompt: 'stop' });
    assert.equal(run('Stop').continue, false);
    run('UserPromptSubmit', { prompt: 'Copy the verified firmware now.' });
    assert.deepEqual(beforeCopy(), {});
    assert.equal(run('PreCompact', { trigger: 'auto' }).continue, false);
    denied();
  } finally {
    rmSync(root, { force: true, recursive: true });
  }
}
console.log('Codex owner continuation passed at 87% and 92%.');
