from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]


def test_frontend_has_combined_search_and_detail_controls():
    html = (ROOT / "app/static/index.html").read_text()
    app_js = (ROOT / "app/static/app.js").read_text()

    for control in ("search-form", "category", "place", "type", "state", "detail"):
        assert f'id="{control}"' in html or f"#{control}" in app_js
    assert "showDetail" in app_js
    assert "historial" in app_js


def test_frontend_does_not_insert_user_text_with_innerhtml():
    app_js = (ROOT / "app/static/app.js").read_text()
    assert "innerHTML" not in app_js
