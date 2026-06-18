from app.text_moderation import moderate_text


def test_safe_text_returns_result():
    result = moderate_text(
        "This is a normal comment about technology."
    )

    assert "label" in result
    assert "score" in result
    assert "reason" in result


def test_harmful_text_returns_result():
    result = moderate_text(
        "This is a hateful and abusive message."
    )

    assert "label" in result
    assert "score" in result
    assert "reason" in result