"""OpenRouter provider routing (Ben 2026-11-28): "any" mode and list mode. Request body and
answer-provider check. No network."""
import copy
import json
from pathlib import Path

import pytest

import exp1.coevolve as co
import exp1.openrouter_model as om
import exp1.run as run

CONFIGS = Path(__file__).parents[2] / "exp1-configs"
PROVIDERS = ["deepinfra/bf16", "crusoe/bf16"]


class FakeResponse:
    def __init__(self, payload):
        self.raw = json.dumps(payload).encode()

    def __enter__(self):
        return self

    def __exit__(self, *args):
        return False

    def read(self):
        return self.raw


def client(tmp_path, monkeypatch, provider_name, providers=PROVIDERS):
    sent = []

    def urlopen(request, timeout):
        sent.append(json.loads(request.data))
        return FakeResponse({"provider": provider_name, "usage": {"cost": 0.0},
                             "choices": [{"finish_reason": "stop",
                                          "message": {"content": json.dumps({"name": "x", "rules": ["r"]})}}]})

    monkeypatch.setenv("OPENROUTER_API_KEY", "test")
    monkeypatch.setattr(om.urllib.request, "urlopen", urlopen)
    monkeypatch.setattr(om.time, "sleep", lambda seconds: None)
    model = om.OpenRouterModel("openai/gpt-oss-120b", run.Journal(tmp_path / "events.jsonl"), 10,
                               {"openrouter_providers": providers, "strict_schema": True})
    return model, sent


@pytest.mark.parametrize("name", ["DeepInfra", "Crusoe"])
def test_request_lists_only_the_providers_and_accepts_them(tmp_path, monkeypatch, name):
    model, sent = client(tmp_path, monkeypatch, name)
    assert model.complete([{"role": "user", "content": "x"}], 1, "blue_constitution_mutation") == \
        {"name": "x", "rules": ["r"]}
    assert sent[0]["provider"] == {"order": PROVIDERS, "allow_fallbacks": False, "require_parameters": True}


def test_answer_from_other_provider_is_rejected(tmp_path, monkeypatch):
    model, sent = client(tmp_path, monkeypatch, "Groq")
    with pytest.raises(om.ModelFailed, match="Groq"):
        model.complete([{"role": "user", "content": "x"}], 1, "blue_constitution_mutation")
    assert len(sent) == om.RETRIES + 1
    assert not list((tmp_path / "model-cache").iterdir())  # a rejected answer is never cached


@pytest.mark.parametrize("name", ["DeepInfra", "Crusoe", "Groq", "SomeOtherProvider"])
def test_any_mode_sends_only_require_parameters_and_accepts_every_provider(tmp_path, monkeypatch, name):
    model, sent = client(tmp_path, monkeypatch, name, providers="any")
    assert model.complete([{"role": "user", "content": "x"}], 1, "blue_constitution_mutation") == \
        {"name": "x", "rules": ["r"]}
    assert sent[0]["provider"] == {"require_parameters": True}
    assert len(sent) == 1
    responses = [json.loads(line) for line in (tmp_path / "events.jsonl").read_text().splitlines()
                 if json.loads(line)["event"] == "model_response"]
    assert [r["provider"] for r in responses] == [name]


@pytest.mark.parametrize("name", ["pilot1-deep-red-vs-blue.json", "pilot2-blue-vs-red.json",
                                  "pilot3-alternating.json"])
def test_pilot_configs_use_any_provider(name):
    config = json.loads((CONFIGS / name).read_text())
    assert config["openrouter_providers"] == "any"
    co.check(config, mock=True, model_given=False)


def test_config_checks_accept_any_or_a_provider_list():
    config = json.loads((CONFIGS / "pilot3-alternating.json").read_text())
    co.check(config, mock=True, model_given=False)
    listed = copy.deepcopy(config)
    listed["openrouter_providers"] = PROVIDERS
    co.check(listed, mock=True, model_given=False)
    for bad in ("deepinfra/bf16", "ANY", [], [""], None):
        broken = copy.deepcopy(config)
        broken["openrouter_providers"] = bad
        with pytest.raises(ValueError, match="openrouter_providers"):
            co.check(broken, mock=True, model_given=False)
    old = copy.deepcopy(config)
    del old["openrouter_providers"]
    old["openrouter_provider"] = "groq"
    with pytest.raises(ValueError, match="openrouter_providers"):
        co.check(old, mock=True, model_given=False)


def test_finished_pilot1_configs_keep_the_old_key():
    for name in ("pilot.json", "pilot-small.json"):
        config = json.loads((CONFIGS / name).read_text())
        assert config["openrouter_provider"] == "groq"
        run.check_config(config, mock=True, model_given=False)


def test_run_check_config_accepts_any_or_a_provider_list():
    config = json.loads((CONFIGS / "pilot.json").read_text())
    for providers in ("any", PROVIDERS):
        changed = copy.deepcopy(config)
        del changed["openrouter_provider"]
        changed["openrouter_providers"] = providers
        run.check_config(changed, mock=True, model_given=False)
    broken = copy.deepcopy(config)
    broken["openrouter_providers"] = "deepinfra/bf16"
    with pytest.raises(ValueError, match="openrouter_providers"):
        run.check_config(broken, mock=True, model_given=False)
