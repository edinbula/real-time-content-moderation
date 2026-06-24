from app.text_model import TextModerationModel


_text_model = None


def load_text_model():
    global _text_model

    if _text_model is None:
        _text_model = TextModerationModel()

    return _text_model


def moderate_text(text):
    model = load_text_model()
    return model.predict(text)