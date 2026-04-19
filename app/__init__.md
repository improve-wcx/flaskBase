# app/__init__.py 实现说明

对应代码文件: `./__init__.py`

## 说明
此文件实现 Flask 应用工厂 `create_app()`，包括：
- 加载 JSON 配置并合并到 Flask 配置中
- 初始化业务日志和异常日志（使用 `app.logger`）
- 注册根路径 `/` 的首页路由，渲染 `templates/index.html`

**双向链接**：
- 代码实现位于 `app/__init__.py` [实现代码](./__init__.py)
- 在功能实现文档 `FID/FID.md` 中被引用：`[实现说明](./app/__init__.md)`