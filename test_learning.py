from jarvis.memory.learning import LearningEngine


def test_learning_similarity_threshold(repo):
    repo.save_workflow("deploy", ["deploy app"], [{"tool": "git_assistant", "parameters": {}}])
    engine = LearningEngine(repo)
    match = engine.workflow_trigger_match("deploy app now")
    assert match is not None
