# app/config/__init__.py 实现说明

对应代码文件: `./__init__.py`

## 说明
此模块提供 `Config` 类，用于读取 `config.json`（JSON 格式）并将配置以字典形式存储在类属性 `_config` 中。`Config.load()` 会读取默认路径 `app/config/config.json`（或自定义路径），并在需要时通过属性或键访问配置项。

**双向链接**：
- 代码实现位于 `app/config/__init__.py` [实现代码](./__init__.py)
- 在功能实现文档 `FID/FID.md` 中被引用：`[实现说明](../FID/FID.md)`