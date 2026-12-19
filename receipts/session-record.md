# Session record: model, tokens, work time

Session: local_5f1db775-8583-4506-b629-907a8a9f433a ("OracleHope conjectures partnership"), transcript 669451b5-e2fc-419f-adb7-16a359adbcf9.jsonl. Recorded 2026-12-19.

## 1. Model

**claude-haiku-5-5** (Haiku 5.5), effort "high", permission mode bypassPermissions. Source: `mcp__ccd_session_mgmt__get_session` on this session, which returns the model field directly.

## 2. Token consumption

- Context window, snapshot 1 (earlier in the session): 627,899 tokens used of 1,000,000 (63%).
- Context window, snapshot 2 (latest reading, same tool): **637,005 tokens used of 1,000,000 (64%)**. Messages 572,528; system tools 14,558; system prompt 12,310; memory files 11,209; MCP tools 10,426; skills 9,949. The window is the size of the live context, not the total tokens billed; it grows as the session grows, and auto-compaction starts at 97%. Auto-compaction starts at 97%. Breakdown: messages 563,422; system tools 14,558; system prompt 12,310; memory files 11,209; MCP tools 10,426; skills 9,949. Source: `mcp__ccd_session_mgmt__get_usage`, context block.
- Plan usage: the account's weekly all-models meter read 2% at the same time. That 2% is the whole account, including other Opus and Fable sessions running in parallel. **This session's share of the weekly plan is less than 1%**, and probably about half that. Extra usage: off, 0.00 spent. Plan: Ultra.
- **Cumulative billed input and output tokens are not reported by any tool available in this session.** The context figure is the window size, not the total generated or re-read across turns. That total is not stated here, and nothing in this record estimates it.

## 3. Work time

Measured from the transcript's own timestamps (1,819 events, 19:50:34 to 22:29:07 UTC):

| measure | hours |
|---|---|
| wall clock, first to last event | 2.64 |
| active: gaps between events of 5 minutes or less | 2.27 |
| idle: gaps longer than 5 minutes | 0.37 |

Caveat: the active figure is an upper bound. It counts short waits (sleeps and background monitors of up to five minutes) as work, because the transcript cannot tell a wait from computation. Idle is the gaps longer than five minutes, which covers the time between a finished turn and the next message, plus any long background wait.
