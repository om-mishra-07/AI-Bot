from jarvis.tools.notes import NotesTool


def test_notes_create_and_list(repo):
    tool = NotesTool(repo)
    create = tool.run({"action": "create", "content": "remember milk"})
    assert create.success

    listed = tool.run({"action": "list"})
    assert listed.success
    assert len(listed.data["notes"]) == 1
