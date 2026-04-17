from postgres_ie_similarity_search.config import settings


def test_default_settings_exist():
    assert settings.db_host
    assert settings.db_port > 0
    assert settings.db_name