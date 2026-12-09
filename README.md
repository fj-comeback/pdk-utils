# pdk-utils

Python 开发工具包：一组常用的工具函数，覆盖字符串、可迭代对象、文件操作、装饰器、字典和时间。

## 安装

```bash
pip install pdk-utils
```

## 快速上手

```python
from pdk import camel_to_snake, chunk, flatten, dedupe, slugify, truncate
from pdk import retry, timed

# 字符串
camel_to_snake("getHTTPResponse")   # -> "get_http_response"
slugify("Hello, 世界! 你好")         # -> "hello-shi-jie-ni-hao"
truncate("一句话很长很长", 4)         # -> "一句…"

# 可迭代对象
list(chunk(range(7), 3))            # -> [(0, 1, 2), (3, 4, 5), (6,)]
flatten([[1, 2], [3, [4]]])         # -> [1, 2, 3, [4]]  只展平一层
list(dedupe([1, 2, 1, 3, 2]))       # -> [1, 2, 3]
list(window([1, 2, 3, 4], 2))       # -> [(1, 2), (2, 3), (3, 4)]  滑动窗口
partition(lambda x: x > 0, [-1, 2]) # -> ([2], [-1])  按谓词分组

# 文件操作
from pdk import read_text, write_text
write_text("out/hello.txt", "你好")
read_text("out/hello.txt")          # -> "你好"（默认 UTF-8，自动创建父目录）

# 装饰器
@retry(times=3, delay=0.5)
def call_flaky_api(): ...

@timed
def slow_function(): ...            # 运行结束时打印耗时

# 字典
from pdk import deep_get, invert, deep_merge
deep_get({"a": {"b": 1}}, "a.b")    # -> 1  按路径取嵌套值，缺失返回 default
invert({"a": 1, "b": 2})            # -> {1: 'a', 2: 'b'}  交换键值
deep_merge({"a": {"x": 1}}, {"a": {"y": 2}})
                                    # -> {'a': {'x': 1, 'y': 2}}  递归合并

# 时间
from pdk import parse_duration, humanize_duration, utc_now_iso
parse_duration("1h30m")             # -> 5400.0
humanize_duration(5400)             # -> "1.5h"
utc_now_iso()                       # -> "2026-01-01T00:00:00Z"
```

## 环境要求

- Python >= 3.10（0.3.1 起不再支持 3.9；3.9 环境请使用 0.1.1）

## 开发

```bash
pip install -e . pytest
pytest
```

## License

MIT
