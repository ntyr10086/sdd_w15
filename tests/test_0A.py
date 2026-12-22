import service
from ai_client import make_fake_ask


def test_make_one_card():
    ask = make_fake_ask("Q: 什麼是 CI？\nA: 自動執行測試。")
    result = service.make_cards("CI 筆記", "基礎", ask)
    assert result["message"] == "已產生 2 張卡片。"