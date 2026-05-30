from jarvis.core.intent_engine import IntentEngine
from jarvis.memory.learning import LearningEngine


class DummyRepo:
    def list_workflows(self):
        return []


def test_intent_falls_back_to_direct_response():
    client = type("C", (), {"chat_stream": lambda *_args, **_kwargs: "not-json"})()
    engine = IntentEngine(client, LearningEngine(DummyRepo()), "llama3")
    result = engine.parse("hello")
    assert result.tool == "direct_response"
