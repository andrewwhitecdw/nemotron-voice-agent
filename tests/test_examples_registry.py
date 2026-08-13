import pytest

import examples_registry


@pytest.fixture
def unlocked_selection(monkeypatch):
    examples = {
        "Generic-Assistant": {
            "label": "Generic Assistant",
            "slots": [],
            "capabilities": [],
            "agent_prompt_keys": [],
            "defaults": {},
            "bot": "some.module:bot",
        },
        "another-example": {
            "label": "Another Example",
            "slots": [],
            "capabilities": [],
            "agent_prompt_keys": [],
            "defaults": {},
            "bot": "some.module:bot",
        },
    }
    selection = examples_registry.Selection(
        raw="all",
        locked=False,
        example_keys=("Generic-Assistant", "another-example"),
        default_key="another-example",
    )
    monkeypatch.setattr(examples_registry, "EXAMPLES", examples)
    monkeypatch.setattr(examples_registry, "_SELECTION", selection)
    yield selection


def test_find_matches_case_sensitive_key(unlocked_selection):
    result = examples_registry.find("Generic-Assistant")
    assert result["key"] == "Generic-Assistant"


def test_find_lowercased_key_falls_back_to_default(unlocked_selection):
    result = examples_registry.find("generic-assistant")
    assert result["key"] == "another-example"


def test_find_empty_value_falls_back_to_default(unlocked_selection):
    result = examples_registry.find("")
    assert result["key"] == "another-example"
