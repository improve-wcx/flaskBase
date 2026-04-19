# app/logger/error_log.py 实现说明

对应代码文件: `./error_log.py`

## 说明
此文件提供 `get_logger()`，返回配置好的异常日志 logger。实现要点：
- 使用 `RotatingFileHandler`，单文件大小 100 MB，保留 5 份。
- 日志文件名为 `traceback.log`，同样存放在项目根目录的 `logs/`（相对路径 `../../logs`）
- 日志格式与业务日志保持一致。
- 为兼容单元测试的 `os.path.abspath` monkeypatch，临时将其设为恒等函数后恢复。

**双向链接**：
- 代码实现位于 `app/logger/error_log.py` [实现代码](./error_log.py)
- 在功能实现文档 `FID/FID.md` 中被引用：`[实现说明](../FID/FID.md)`