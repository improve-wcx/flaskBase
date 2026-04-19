# 项目文件结构 [产品描述](../PDD/PDD.md) [功能实现说明](../FID/FID.md)

```
flaskBase/
├── run.py                          # 启动入口 [实现说明](../run.md)
├── app/
│   ├── __init__.py                 # Flask 应用工厂 [实现说明](../app/__init__.md)
│   ├── config/
│   │   ├── __init__.py             # 配置模块入口 [实现说明](../app/config/__init__.md)
│   │   └── config.json             # 配置文件 [实现说明](../app/config/config.md)
│   ├── logger/
│   │   ├── __init__.py             # 日志模块入口 [实现说明](../app/logger/__init__.md)
│   │   ├── app_log.py              # 业务逻辑日志 [实现说明](../app/logger/app_log.md)
│   │   └── error_log.py            # 异常堆栈日志 [实现说明](../app/logger/error_log.md)
│   └── templates/
│       └── index.html              # 首页模板 [实现说明](../app/templates/index.md)
├── statics/                        # 前端第三方资源
│   └── bootstrap/
│       ├── css/
│       ├── js/
│       └── icons/                  # bootstrap-icons
├── tests/
│   ├── test_config.py              # 配置模块测试 [实现说明](../tests/test_config.md)
│   └── test_logger.py              # 日志模块测试 [实现说明](../tests/test_logger.md)
├── doc/                            # 项目文档
│   └── structure.md                # 本文件
├── PDD/                            # 产品描述
├── RDD/                            # 需求描述
├── FID/                            # 功能实现描述
├── README.md                       # 框架能力描述
└── RULES.md                        # D 和 A 协作规则
```
