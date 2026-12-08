from pdk import ensure_dir, read_text, write_text, safe_filename


def test_write_and_read_roundtrip(tmp_path):
    target = tmp_path / "sub" / "hello.txt"
    assert write_text(target, "你好") == target
    assert read_text(target) == "你好"


def test_write_text_creates_parent_dirs(tmp_path):
    target = tmp_path / "a" / "b" / "c" / "file.txt"
    write_text(target, "content")
    assert read_text(target) == "content"


def test_ensure_dir(tmp_path):
    d = ensure_dir(tmp_path / "x" / "y")
    assert d.is_dir()
    assert ensure_dir(d) == d  # 幂等


def test_safe_filename():
    assert safe_filename('报告<2026>|"最终版".txt') == "报告_2026___最终版_.txt"
    assert safe_filename("trailing dots. ") == "trailing dots"
    assert safe_filename("///") == "___"
    assert safe_filename("...") == "unnamed"
