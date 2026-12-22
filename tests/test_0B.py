import service
from ai_client import make_fake_ask


def test_notes_too_long():
    ask = make_fake_ask("Q: 問題\nA: 答案")
    result = service.make_cards("字" * 1001, "基礎", ask)
    assert result["ok"] is False
