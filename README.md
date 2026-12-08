# pdk-utils

Python 开发工具包：一组常用的工具函数，覆盖字符串、可迭代对象、文件操作和装饰器。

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

# 文件操作
from pdk import read_text, write_text
write_text("out/hello.txt", "你好")
read_text("out/hello.txt")          # -> "你好"（默认 UTF-8，自动创建父目录）

# 装饰器
@retry(times=3, delay=0.5)
def call_flaky_api(): ...

@timed
def slow_function(): ...            # 运行结束时打印耗时
```

## 开发

```bash
pip install -e . pytest
pytest
```

## License

MIT
