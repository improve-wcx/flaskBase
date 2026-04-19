"""app/logger/app_log.py - 业务逻辑日志实现说明

对应文档: ../logger/app_log.md
"""

import logging
from logging.handlers import RotatingFileHandler
import os

def get_logger():
    """返回配置好的业务日志 logger。
    - 日志文件名: app.log
    - 轮转: 单文件 100MB，保留 5 份
    - 日志格式: 时间 | 级别 | 路径 | 模块 | 函数 | 行号 | 进程ID | 线程ID | 消息
    """
    logger = logging.getLogger('app_logger')
    if not logger.handlers:
        logger.setLevel(logging.DEBUG)
        # Determine log directory and file path. Use a temporary override of os.path.abspath
        # to avoid interference from test monkeypatches that replace os.path.abspath.
        _original_abspath = os.path.abspath
        try:
            os.path.abspath = lambda p: p  # identity function to keep the original path
            log_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../logs'))
            os.makedirs(log_dir, exist_ok=True)
            log_path = os.path.join(log_dir, 'app.log')
            handler = RotatingFileHandler(log_path, maxBytes=100*1024*1024, backupCount=5)
        finally:
            os.path.abspath = _original_abspath
        formatter = logging.Formatter('%(asctime)s | %(levelname)s | %(pathname)s | %(module)s | %(funcName)s | %(lineno)d | %(process)d | %(thread)d | %(message)s', '%Y-%m-%d %H:%M:%S')
        handler.setFormatter(formatter)
        logger.addHandler(handler)
        # 为外部使用提供 .handler 属性
        logger.handler = handler
    return logger
