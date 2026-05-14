# Project Structure

## 目录约定

- `config/`：环境、headers 等公共配置。只放非敏感配置。
- `data/`：测试数据。按业务域拆分，例如 `users.yaml`、`orders.yaml`。
- `src/api_test_framework/core/`：框架核心能力。
- `src/api_test_framework/models/`：响应、配置等结构化模型。
- `src/api_test_framework/utils/`：无业务语义的工具函数。
- `tests/`：测试用例。文件名使用 `test_<domain>.py`。
- `reports/`：本地测试报告产物。报告内容不提交。
- `docs/`：设计、计划、结构说明。

## 命名约定

- 测试文件：`test_users.py`
- 测试函数：`test_query_user_list`
- 测试数据文件：`users.yaml`
- 框架模块：使用小写加下划线，例如 `yaml_loader.py`

## 清理约定

- 可以清理 `.pytest_cache/`、`__pycache__/`、`reports/allure-results/`。
- 不要删除 `reports/.gitkeep`。
- 不要提交 `.env`、token、密码、密钥或真实生产数据。

## 新增能力流程

1. 先补测试，确认失败。
2. 再补最小实现。
3. 跑相关测试。
4. 最后跑全量 `pytest -v`。
