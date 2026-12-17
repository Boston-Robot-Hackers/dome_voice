# I05 An empty reply from Claude stops llm_node

**Priority**: High

**Date Created:** 2026-12-17

## Symptom

`Conversation.ask` raises `RuntimeError` when Claude returns no text and no tool call.
`llm_node.answer` catches only `anthropic.APIError`, so the error leaves the callback and
the node stops. The robot gets no `/voice/llm_reply`, though every input is promised one.

## What was checked

Reproduced with a fake client. How often Claude does this is not known.

Related: I03.

## Closed 2026-12-17

`Conversation.ask` raises `EmptyReply`; `llm_node` logs it and asks the user to try again.
Tested with a fake client.
