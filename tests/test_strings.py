import pytest

from pdk import camel_to_snake, snake_to_camel, slugify, truncate


@pytest.mark.parametrize(
    "given, expected",
    [
        ("getHTTPResponse", "get_http_response"),
        ("HTTPResponse", "http_response"),
        ("simple", "simple"),
        ("getHTTPResponseCode", "get_http_response_code"),
        ("parseXML2Data", "parse_xml2_data"),
    ],
)
def test_camel_to_snake(given, expected):
    assert camel_to_snake(given) == expected


@pytest.mark.parametrize(
    "given, expected",
    [
        ("get_http_response", "getHttpResponse"),
        ("get-http-response", "getHttpResponse"),
        ("simple", "simple"),
    ],
)
def test_snake_to_camel(given, expected):
    assert snake_to_camel(given) == expected


@pytest.mark.parametrize(
    "given, expected",
    [
        ("Hello, 世界! 你好", "hello-世界-你好"),
        ("  Multiple   spaces -- and__tabs ", "multiple-spaces-and-tabs"),
        ("!!", ""),
    ],
)
def test_slugify(given, expected):
    assert slugify(given) == expected


def test_truncate():
    assert truncate("一句话很长很长", 4) == "一句话…"
    assert truncate("short", 10) == "short"
    assert truncate("abcdef", 6) == "abcdef"
    assert truncate("abcdef", 3) == "ab…"
    with pytest.raises(ValueError):
        truncate("x", 0)


def test_camel_to_snake_roundtrip():
    assert camel_to_snake(snake_to_camel("get_http_response")) == "get_http_response"
