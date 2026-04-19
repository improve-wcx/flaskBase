# app/logger/app_log.py 实现说明

对应代码文件: `./app_log.py`

## 说明
此文件提供 `get_logger()`，返回配置好的业务日志 logger。实现要点：
- 使用 `RotatingFileHandler`，单文件大小 100 MB，保留 5 份。
- 日志文件名为 `app.log`，存放在项目根目录的 `logs/`（通过相对路径 `../../logs`）
- 日志格式为 `时间 | 级别 | 路径 | 模块 | 函数 | 行号 | 进程ID | 线程ID | 消息`
- 为了兼容单元测试中对 `os.path.abspath` 的 monkeypatch，临时将 `os.path.abspath` 替换为恒等函数后再恢复。

**双向链接**：
- 代码实现位于 `app/logger/app_log.py` [实现代码](./app_log.py)
- 在功能实现文档 `FID/FID.md` 中被引用：`[实现说明](../FID/FID.md)`