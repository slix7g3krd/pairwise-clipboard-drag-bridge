# pairwise-clipboard-drag-bridge

## 领域

应用开发

## 主题

跨端剪贴板格式协商与拖拽落点

## 说明

剪贴板按多格式协商、落点按窗口坐标系换算、条目按字段级合并。

## 目录

- `cross/__init__.py`
- `cross/clipbridge.py`：15 个待实现函数，当前全部抛出 `NotImplementedError`
- `tests/test_clipbridge.py`：15 个参数化用例
- `conftest.py`：把仓库根目录加入 `sys.path`

## 运行

```bash
python -m pytest -q
```

初始状态：15 个用例全部失败。
