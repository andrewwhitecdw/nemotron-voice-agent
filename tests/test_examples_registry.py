from unittest import mock

from examples_registry import EnrichedExample, _resolve_service_default


def test_resolve_service_default_does_not_use_unrelated_cloud_fallback():
    """When the requested local service exists but is unreachable and the cloud
    catalog lacks that exact key, resolution must stay tied to the requested
    service id instead of returning the first arbitrary cloud entry in the
    category.
    """
    example: EnrichedExample = {
        "id": "test-example",
        "key": "test-example",
        "label": "Test",
        "slots": [],
        "capabilities": [],
        "agent_prompt_keys": [],
        "defaults": {},
        "bot": "some.bot:fn",
    }
    local = {
        "llm": {"my-local-llm": {"name": "My Local LLM", "server": "http://unreachable:8000/v1"}},
    }
    cloud = {
        "llm": {"unrelated-cloud-llm": {"name": "Unrelated Cloud LLM", "server": "https://cloud.example/v1"}},
    }

    with mock.patch("examples_registry._load_service_catalogs", return_value=(cloud, local)), \
         mock.patch("examples_registry.is_endpoint_reachable", return_value=False):
        result = _resolve_service_default(example, "llm", "my-local-llm")

    assert result["source"] == "self-hosted"
