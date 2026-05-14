# Python API Test Framework Design

## 目标

从 0 到 1 搭建一个基于 Python 的 REST API 自动化测试框架。第一版优先解决测试工程的基础问题：用例可组织、请求可复用、配置可切换、数据可外置、断言可沉淀、报告可生成，并为后续接入 CI 留出边界。

第一版不做平台化，不做 Web 管理端，不做复杂 DSL，不直接修改 CI/CD 配置。

## 技术选型

- `pytest`：测试运行器、fixture、参数化、插件生态。
- `httpx`：HTTP 客户端，支持同步/异步扩展，第一版使用同步模式。
- `pydantic`：结构化响应模型和配置校验。
- `PyYAML`：加载环境配置和测试数据。
- `allure-pytest`：生成测试报告。
- Python 版本：建议 `>=3.10`。

## 项目结构

```text
api-auto-framework/
├─ AGENTS.md
├─ README.md
├─ pyproject.toml
├─ pytest.ini
├─ .gitignore
├─ config/
│  ├─ env.yaml
│  └─ headers.yaml
├─ data/
│  └─ users.yaml
├─ src/
│  └─ api_test_framework/
│     ├─ __init__.py
│     ├─ core/
│     │  ├─ __init__.py
│     │  ├─ assertions.py
│     │  ├─ client.py
│     │  ├─ config.py
│     │  └─ logger.py
│     ├─ models/
│     │  ├─ __init__.py
│     │  └─ response.py
│     └─ utils/
│        ├─ __init__.py
│        └─ yaml_loader.py
├─ tests/
│  ├─ conftest.py
│  └─ test_users.py
├─ reports/
│  └─ .gitkeep
└─ docs/
   └─ project-structure.md
```

## 目录约定

- `config/`：只放环境和公共请求配置，不放密钥。
- `data/`：放测试数据，按业务域拆分文件。
- `src/api_test_framework/core/`：放框架核心能力，例如客户端、配置、断言、日志。
- `src/api_test_framework/models/`：放通用数据模型。
- `src/api_test_framework/utils/`：放无业务语义的工具函数。
- `tests/`：放测试用例，按业务域命名，例如 `test_users.py`。
- `reports/`：放本地报告产物，原则上不提交报告内容。
- `docs/`：放项目说明和设计文档。

## 核心能力

### 配置加载

`config/env.yaml` 定义多个环境，例如 `dev`、`test`、`stage`。运行时通过命令行参数 `--env` 选择环境，默认使用 `test`。

配置中允许出现环境变量占位符，例如 `${API_TOKEN}`。框架只读取环境变量，不把 token 写入仓库。

### HTTP 客户端

`ApiClient` 统一封装 GET、POST、PUT、PATCH、DELETE 请求，负责：

- 拼接 `base_url` 和接口路径。
- 注入默认 headers。
- 支持请求级 headers 覆盖。
- 记录请求方法、URL、状态码、耗时。
- 返回统一响应对象。

### 断言能力

第一版提供轻量公共断言：

- 状态码断言。
- 响应时间断言。
- JSON 字段存在断言。
- JSON 字段值断言。
- 响应 JSON 解析断言。

复杂业务断言放在具体测试用例中，不提前抽象。

### 数据驱动

测试数据使用 YAML 管理。第一版提供 `load_yaml` 工具函数，由测试用例配合 `pytest.mark.parametrize` 使用。

### 报告

通过 `allure-pytest` 生成 Allure 原始结果。框架提供推荐命令，不自动打开浏览器，不依赖本地必须安装 Allure CLI。

## 示例用例范围

第一版提供一个 `users` 示例用例文件，使用公开可访问的示例 API 或可配置的本地/测试环境 API。

示例覆盖：

- 查询用户列表。
- 查询单个用户。
- 创建用户。
- 参数化测试数据。

如果目标环境不可用，示例用例应明确失败原因，而不是吞掉错误或跳过真实问题。

## 运行方式

推荐命令：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -e .[dev]
pytest
pytest --env test
pytest --alluredir reports/allure-results
```

## 安全边界

- 不提交 `.env`。
- 不把 token、密码、密钥写入配置文件。
- 不在日志中输出完整敏感 header。
- 不修改 CI/CD 配置，除非用户单独确认。

## 暂不实现

- Web 测试平台。
- 接口用例 DSL。
- 数据库 schema 变更或测试数据迁移。
- Mock 服务。
- 性能测试。
- 安全扫描。
- 自动发布或部署。

## 验收标准

- 项目可以通过 `pytest` 启动测试。
- 示例用例能展示配置加载、HTTP 请求、公共断言、数据驱动。
- 项目结构和命名符合本文档约定。
- README 包含安装、运行、目录说明和扩展方式。
- 不出现硬编码密钥或 token。
