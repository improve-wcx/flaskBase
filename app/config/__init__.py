"""app/config/__init__.py - 配置模块实现说明

对应文档: ../config/__init__.md
"""

import json
import os

class Config:
    """加载 JSON 配置文件并提供属性访问。
    默认路径为 `app/config/config.json`。
    """
    _config = {}

    @classmethod
    def load(cls, path=None):
        if path is None:
            base_dir = os.path.abspath(os.path.dirname(__file__))
            path = os.path.join(base_dir, 'config.json')
        with open(path, 'r', encoding='utf-8') as f:
            cls._config = json.load(f)
        return cls

    def __getattr__(self, item):
        return self._config.get(item)

    def __getitem__(self, key):
        return self._config.get(key)
