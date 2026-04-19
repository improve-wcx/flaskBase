# app/logger/__init__.md 实现说明

对应代码文件: `./__init__.py`

## 说明
该包聚合日志模块的入口，导出两个函数：
- `app_log` – 业务逻辑日志获取函数，来自 `app/logger/app_log.py`
- `error_log` – 异常堆栈日志获取函数，来自 `app/logger/error_log.py`

**双向链接**：
- 代码实现位于 `app/logger/__init__.py` [实现代码](./__init__.py)
- 在功能实现文档 `FID/FID.md` 中被引用：`[实现说明](../FID/FID.md)`