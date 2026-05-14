# Python REST API 自动化测试框架

结论：这是一个基于 `pytest + httpx + pydantic + PyYAML` 的轻量接口自动化框架，第一版聚焦 REST API 测试工程基础能力。

## 环境要求

- Python 3.10+
- 建议使用虚拟环境

## 安装

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -e .[dev]
```

## 运行

```powershell
pytest
pytest --env test
pytest --alluredir reports/allure-results
```

`--env` 对应 `config/env.yaml` 中的环境名。不传时使用配置文件里的 `default`。

## 目录结构

```text
config/                         环境和公共请求配置
data/                           测试数据
src/api_test_framework/core/    客户端、配置、断言、日志
src/api_test_framework/models/  响应模型
src/api_test_framework/utils/   通用工具
tests/                          测试用例
reports/                        本地报告产物
docs/                           项目文档
```

## 配置

`config/env.yaml` 定义环境：

```yaml
default: test
environments:
  test:
    base_url: https://jsonplaceholder.typicode.com
    timeout: 10
```

`config/headers.yaml` 定义公共 headers：

```yaml
common:
  Accept: application/json
  Content-Type: application/json
```

不要把 token、密码、密钥写入配置文件。需要 token 时使用环境变量占位：

```yaml
common:
  Authorization: Bearer ${API_TOKEN}
```

## 写用例

推荐用例形态：

```python
from api_test_framework.core.assertions import assert_status_code


def test_query_users(api_client):
    response = api_client.get("/users")

    assert_status_code(response, 200)
```

数据驱动示例见 `data/users.yaml` 和 `tests/test_users.py`。

## 扩展方式

- 新业务域：新增 `tests/test_<domain>.py` 和 `data/<domain>.yaml`。
- 新公共断言：补 `tests/test_assertions.py`，再改 `src/api_test_framework/core/assertions.py`。
- 新配置字段：补 `tests/test_config.py`，再改 `src/api_test_framework/core/config.py`。
- 新请求能力：补 `tests/test_client.py`，再改 `src/api_test_framework/core/client.py`。

## 报告

安装开发依赖后可生成 Allure 原始结果：

```powershell
pytest --alluredir reports/allure-results
```

本框架不要求本机必须安装 Allure CLI。若已安装，可自行使用 `allure serve reports/allure-results` 查看报告。
