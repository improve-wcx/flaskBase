import os
import logging
from logging.handlers import RotatingFileHandler
import pytest
from app.logger.app_log import get_logger as get_app_logger
from app.logger.error_log import get_logger as get_error_logger

def test_app_logger_creation(tmp_path, monkeypatch):
    # Ensure logs directory is inside a temporary path
    logs_dir = tmp_path / "logs"
    monkeypatch.setattr('os.path.abspath', lambda p: str(logs_dir))
    logger = get_app_logger()
    # Logger should have a RotatingFileHandler attached
    handlers = logger.handlers
    assert any(isinstance(h, RotatingFileHandler) for h in handlers)
    # Verify log file path ends with app.log
    file_handler = next(h for h in handlers if isinstance(h, RotatingFileHandler))
    assert file_handler.baseFilename.endswith('app.log')

def test_error_logger_creation(tmp_path, monkeypatch):
    logs_dir = tmp_path / "logs"
    monkeypatch.setattr('os.path.abspath', lambda p: str(logs_dir))
    logger = get_error_logger()
    handlers = logger.handlers
    assert any(isinstance(h, RotatingFileHandler) for h in handlers)
    file_handler = next(h for h in handlers if isinstance(h, RotatingFileHandler))
    assert file_handler.baseFilename.endswith('traceback.log')
