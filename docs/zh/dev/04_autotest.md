# 自动化测试

```bash
pytest -v tests/unit
# 先配置 tests/e2e/cfg.py（阅读 tests/e2e/README.md）
pytest -v tests/e2e
pytest -v tests/e2e/test_auth.py::test_auth
```

## 覆盖率测试

```bash
coverage run -m pytest
```

## 覆盖率报告

```bash
coverage html
```

## 静态类型检查

```bash
mypy --ignore-missing-imports ac_core tests
```
