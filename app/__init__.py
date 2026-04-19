"""app/__init__.py - Flask 应用工厂实现说明

对应文档: ../app/__init__.md
"""

import logging
from flask import Flask
from .config import Config
from .logger import app_log, error_log

def create_app():
    """创建并返回 Flask 应用实例。
    - 加载配置
    - 初始化日志
    - 注册路由（首页）
    """
    app = Flask(__name__)
    # 加载配置
    # 读取 JSON 配置文件并将其合并到 Flask 配置中
    Config.load()
    if hasattr(Config, '_config'):
        app.config.update(Config._config)
    # 初始化日志
    app.logger.handlers = []  # 清除默认处理器
    app.logger.setLevel(logging.DEBUG)
    app.logger.addHandler(app_log.get_logger().handler)
    app.logger.addHandler(error_log.get_logger().handler)
    # 注册首页路由
    @app.route('/')
    def index():
        from flask import render_template
        return render_template('index.html')
    return app
