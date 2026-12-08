"""字符串工具。"""

import re
import unicodedata

_SNAKE_1 = re.compile(r"([A-Z]+)([A-Z][a-z])")
_SNAKE_2 = re.compile(r"([a-z\d])([A-Z])")


def camel_to_snake(name: str) -> str:
    """驼峰命名转下划线命名，能正确处理连续大写缩写。

    >>> camel_to_snake("getHTTPResponse")
    'get_http_response'
    """
    s = _SNAKE_1.sub(r"\1_\2", name)
    s = _SNAKE_2.sub(r"\1_\2", s)
    return s.lower()


def snake_to_camel(name: str) -> str:
    """下划线/连字符命名转小驼峰命名。

    >>> snake_to_camel("get_http_response")
    'getHttpResponse'
    """
    parts = re.split(r"[_\-]+", name)
    return parts[0] + "".join(p[:1].upper() + p[1:] for p in parts[1:] if p)


def slugify(text: str) -> str:
    """把任意文本转成 URL 友好的 slug（小写、非字母数字转成单个连字符）。

    保留 Unicode 字母（包括中文），去除标点：

    >>> slugify("Hello, 世界! 你好")
    'hello-世界-你好'
    """
    text = unicodedata.normalize("NFKC", text).lower().strip()
    text = re.sub(r"[^\w\s-]", "", text)  # 去掉标点等符号，\w 保留 Unicode 字母数字
    text = re.sub(r"[\s_-]+", "-", text)  # 空白/下划线/连续连字符 -> 单个连字符
    return text.strip("-")


def truncate(text: str, width: int, suffix: str = "…") -> str:
    """超过 width 个字符时截断并追加省略符号。

    >>> truncate("一句话很长很长", 4)
    '一句话…'
    """
    if width <= 0:
        raise ValueError("width must be a positive integer")
    if len(text) <= width:
        return text
    if len(suffix) >= width:
        return text[:width]
    return text[: width - len(suffix)] + suffix
