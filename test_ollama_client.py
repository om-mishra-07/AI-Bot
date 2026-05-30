from jarvis.core.ollama_client import OllamaClient


def test_list_models_handles_unavailable_server():
    client = OllamaClient(base_url="http://127.0.0.1:9")
    models = client.list_models()
    assert models == []
