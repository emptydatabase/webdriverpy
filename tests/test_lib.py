from conftest import html_path


def test_hello(session):
    session.navigate_to(html_path("hello"))
    source = session.get_page_source()
    assert source == '<html><head></head><body>Hello World!</body></html>'
