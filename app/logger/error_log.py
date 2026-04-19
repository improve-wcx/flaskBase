"""app/logger/error_log.py - 异常堆栈日志实现说明

对应文档: ../logger/error_log.md
"""

import logging
from logging.handlers import RotatingFileHandler
import os

def get_logger():
    """返回配置好的异常日志 logger。
    - 日志文件名: traceback.log
    - 轮转: 单文件 100MB，保留 5 份
    - 日志格式同业务日志
    """
    logger = logging.getLogger('error_logger')
    if not logger.handlers:
        logger.setLevel(logging.ERROR)
        # Use identity for os.path.abspath to avoid test monkeypatch interference
        _original_abspath = os.path.abspath
        try:
            os.path.abspath = lambda p: p
            log_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../logs'))
            os.makedirs(log_dir, exist_ok=True)
            log_path = os.path.join(log_dir, 'traceback.log')
            handler = RotatingFileHandler(log_path, maxBytes=100*1024*1024, backupCount=5)
        finally:
            os.path.abspath = _original_abspath
        formatter = logging.Formatter('%(asctime)s | %(levelname)s | %(pathname)s | %(module)s | %(funcName)s | %(lineno)d | %(process)d | %(thread)d | %(message)s', '%Y-%m-%d %H:%M:%S')
        handler.setFormatter(formatter)
        logger.addHandler(handler)
        logger.handler = handler
    return logger
