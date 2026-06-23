from app.text_model import text_model


def moderate_text(text):
    return text_model.predict(text)