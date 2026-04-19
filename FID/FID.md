# 个人网站功能实现说明 [需求描述](../RDD/RDD.md) [产品描述](../PDD/PDD.md)

## web网站技术选型
使用 Python Flask 实现，暂时不做性能要求，注重功能实现。
方便排查问题，需要有相对完备的日志模块、配置模块、单元测试模块。
前端选型 Bootstrap，资源文件已经在 `statics` 目录下，字体需要 A 安装 `bootstrap-icons`。

## 项目文件结构
详见 [项目文件结构](../doc/structure.md)

### 配置模块 [实现说明](./app/config/__init__.md)
支持配置绑定 IP、端口、日志路径、日志级别；
使用 JSON 格式维护，配置文件路径为 `app/config/config.json`。

默认配置：
```json
{
    "host": "127.0.0.1",
    "port": 5000,
    "log_path": "./logs",
    "log_level": "DEBUG"
}
```

`Config` 类负责加载和提供配置项，启动时通过 `Config.load(path)` 从 JSON 文件读取配置。

### 日志模块
支持两个类型的日志：业务逻辑日志、发生异常时的堆栈日志。

日志模块基于 Python `logging`，使用 `RotatingFileHandler` 实现文件轮转：
- 单文件上限 100MB
- 保留 5 个备份
- 日志格式：`时间 | 级别 | 路径 | 模块 | 函数 | 行号 | 进程ID | 线程ID | 消息`

#### 业务逻辑日志 [实现说明](./app/logger/app_log.md)
- 记录应用运行中的关键业务事件
- 日志文件：`app.log`
- 通过 `app_log.get_logger()` 获取 logger 实例

#### 异常堆栈日志 [实现说明](./app/logger/error_log.md)
- 记录异常发生时的完整堆栈信息
- 日志文件：`traceback.log`
- 通过 `error_log.get_logger()` 获取 logger 实例

### Flask 应用工厂 [实现说明](./app/__init__.md)
使用 Flask 应用工厂模式创建应用实例：
1. 加载配置
2. 初始化日志
3. 注册路由

### 首页模板 [实现说明](./app/templates/index.md)
主题为"出发地"，使用 Bootstrap 实现响应式布局，支持多端访问。

### 启动入口 [实现说明](./run.md)
`run.py` 作为启动入口，调用应用工厂创建应用并启动服务。

### 单元测试
使用 pytest 框架，测试文件位于 `tests/` 目录。
- [配置模块测试](./tests/test_config.md)
- [日志模块测试](./tests/test_logger.md)
