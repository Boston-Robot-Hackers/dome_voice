#!/usr/bin/env python3
# test_llm_node.py — every input gets exactly one reply, whatever Claude answers
# Author: Pito Salas and Claude Code
# Version: 1
# Created: 2026-12-17
# Updated: 2026-12-17
# Open Source Under MIT license
"""`anthropic` and `faster_whisper` are installed only on the VM, so both are
replaced here; the node itself is never built."""

import importlib
import sys
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest

from dome_voice.llm_turn import EmptyReply


class FakeApiError(Exception):
    pass


@pytest.fixture
def module(monkeypatch):
    anthropic = SimpleNamespace(APIError=FakeApiError, Anthropic=MagicMock())
    monkeypatch.setitem(sys.modules, "anthropic", anthropic)
    monkeypatch.setitem(sys.modules, "faster_whisper", MagicMock())
    monkeypatch.delitem(sys.modules, "dome_voice.llm_node", raising=False)
    yield importlib.import_module("dome_voice.llm_node")
    sys.modules.pop("dome_voice.llm_node", None)


@pytest.mark.parametrize("failure", [EmptyReply("nothing"), FakeApiError("down")])
def test_a_failed_turn_is_answered_once_and_sends_no_intent(module, failure):
    node = MagicMock()
    node.conversation.ask.side_effect = failure
    module.LlmNode.answer(node, "what time is it")
    node.publish_reply.assert_called_once()
    assert node.publish_reply.call_args.args[0]
    node.intent_pub.publish.assert_not_called()
