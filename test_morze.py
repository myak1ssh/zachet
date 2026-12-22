import pytest
from morze import Morzecode

@pytest.fixture
def morse():
    return Morzecode()


def test(morse, tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)

    text = 'A B'
    result = morse.encode_text(text)
    name = morse.save(text, result)

    with open(name, 'r', encoding='utf-8') as f:
        assert f.read() == 'A B\n\n.-\n-...\n'