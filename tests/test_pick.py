import json
from types import SimpleNamespace

from kino import Choice, Pick, pick

FILMS = [
    {"id": "a1", "title": "Один", "year": 2000, "minutes": 90, "description": "Описание один."},
    {"id": "a2", "title": "Два", "year": 2001, "minutes": 100, "description": "Описание два."},
]


class StubClient:
    """Заглушка вместо клиента: возвращает готовый ответ, без сети."""

    def __init__(self, parsed):
        message = SimpleNamespace(parsed=parsed, refusal=None)
        choice = SimpleNamespace(message=message, finish_reason="stop")
        response = SimpleNamespace(choices=[choice], usage=None)
        self.chat = SimpleNamespace(
            completions=SimpleNamespace(parse=lambda **kwargs: response)
        )


def run(parsed, tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)  # журнал пишется во временную папку
    return pick(StubClient(parsed), "stub-model", "запрос", FILMS)


def test_ok(tmp_path, monkeypatch):
    parsed = Choice(status="ok", reason="r", picks=[Pick(film_id="a1", why="w")])
    assert run(parsed, tmp_path, monkeypatch) == ("ok", ["a1"])
    row = json.loads((tmp_path / "calls.jsonl").read_text(encoding="utf-8"))
    assert row["status"] == "ok" and row["ids"] == ["a1"]


def test_foreign_id(tmp_path, monkeypatch, capsys):
    parsed = Choice(
        status="ok",
        reason="r",
        picks=[Pick(film_id="a1", why="w"), Pick(film_id="zzz", why="w")],
    )
    outcome, ids = run(parsed, tmp_path, monkeypatch)
    assert (outcome, ids) == ("invalid", [])
    assert "Один" not in capsys.readouterr().out  # даже верный фильм не показан
    row = json.loads((tmp_path / "calls.jsonl").read_text(encoding="utf-8"))
    assert row["rejected"] == ["zzz"]


def test_duplicate(tmp_path, monkeypatch):
    parsed = Choice(
        status="ok",
        reason="r",
        picks=[Pick(film_id="a1", why="w"), Pick(film_id="a1", why="w")],
    )
    assert run(parsed, tmp_path, monkeypatch) == ("invalid", [])


def test_no_match(tmp_path, monkeypatch):
    parsed = Choice(status="no_match", reason="нет", picks=[])
    assert run(parsed, tmp_path, monkeypatch) == ("no_match", [])