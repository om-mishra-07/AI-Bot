
def test_repository_note_roundtrip(repo):
    note_id = repo.save_note("Title", "Body", "tag")
    assert note_id > 0
    notes = repo.list_notes()
    assert len(notes) == 1
    assert notes[0]["title"] == "Title"
