# 文档

英文文档位于 `docs/` 根目录，中文文档位于 `docs/zh/`，页面侧边栏顶部可以切换中英文。

从代码自动生成文档

```bash
sphinx-apidoc -f -o docs/ ac_core/
```

该命令会强制覆盖以下文件

```text
docs/ac_core.rst.
docs/ac_core.interfaces.rst.
docs/ac_core.modal.rst.
docs/ac_core.utils.rst.
docs/modules.rst.
```

## 生成静态 HTML 文档

```bash
cd docs
make html
```

输出文件位于 `./docs/_build/html/`

## 实时预览文档

```bash
cd docs && make clean && cd .. && sphinx-apidoc -f -o docs/ ac_core/ && cd docs && make html && cd ..
```
