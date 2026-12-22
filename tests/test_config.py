import config


def test_levels():
    assert "基礎" in config.LEVELS
    assert "進階" in config.LEVELS


def test_card_count():
    assert config.CARD_COUNT == 3


def test_max_input_chars():
    assert config.MAX_INPUT_CHARS == 1000