import importlib

from website import twitterfy


def test_search_twitter_empty_keyword_returns_message():
    assert twitterfy.search_twitter("") == "Nenhuma palavra selecionada"


def test_search_twitter_handles_api_errors_gracefully(monkeypatch):
    class FakeAPI:
        def search(self, *args, **kwargs):
            raise RuntimeError("network error")

    monkeypatch.setattr(twitterfy, "api", FakeAPI())

    result = twitterfy.search_twitter("python")

    assert "Erro" in result
    assert "Twitter" in result
