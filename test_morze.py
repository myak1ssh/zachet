import pytest
from morze import Morzecode


@pytest.fixture
def morse():
    return Morzecode()


def test_save(morse, tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)

    text = 'A B'
    result = morse.encode_text(text)
    name = morse.save(text, result)

    with open(name, 'r', encoding='utf-8') as f:
        assert f.read() == 'A B\n\n.-\n-...\n'


def test_word(morse):
    text = 'HEY'
    result = morse.encode_text(text)

    assert result == ['.... . -.--']


def test_register(morse):
    assert morse.encode_text('Hello') == morse.encode_text('HELLO')


def test_words(morse):
    text = 'AB CD'
    result = morse.encode_text(text)

    assert result == ['.- -...', '-.-. -..']


def test_numbers(morse):
    text = '123'
    result = morse.encode_text(text)

    assert result == ['.---- ..--- ...--']

def test_language(morse):
    with pytest.raises(ValueError, match='Invalid language'):
        morse.encode_text('Привет')
