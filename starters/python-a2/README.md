# Python A2 工程模板 — TaskFlow

**可独立解压运行的 DDD + Clean Architecture 参考工程。**

TaskFlow 是一个轻量本地任务生命周期系统，用实际代码说明领域、应用、基础设施、接口、契约、测试如何协作；不是完整企业任务管理产品。

## 快速开始 (Quick start)

需要 Python 3.10+；无需第三方依赖、API Key、数据库服务或网络。测试使用 SQLite 临时数据库；运行示例会在当前目录创建 taskflow.db。

```sh
python scripts/check.py
python scripts/run.py --db taskflow.db create T1 "Write contract" alice
python scripts/run.py --db taskflow.db start T1
python scripts/run.py --db taskflow.db complete T1
python scripts/run.py --db taskflow.db list
```

Commands: create, start, complete, cancel, list. All commands return JSON. Invalid operations return exit code 2 and an error on stderr. The example uses a CLI adapter and SQLite repository; replace them or add HTTP adapters when an approved use case warrants it. No authentication or multi-user authorization is provided.

## What / Why / How

| 目录 | What | Why | How |
|---|---|---|---|
| domain | Task, Status, invariant | 独立于 DB/CLI | 修改业务规则需更新契约和领域测试 |
| application | Use cases, repository port | 组织业务流程 | 注入 repository 与 clock |
| infrastructure | SQLite implementation | 隔离 I/O | 通过接口实现持久化和 CAS 更新 |
| interfaces | CLI adapter | 协议与业务解耦 | 参数解析、序列化、错误映射 |
| scripts | Composition/entry/check | 低摩擦启动 | 运行 check.py/run.py |
| docs | 可追溯工程记忆 | AI 跨会话理解项目 | 按业务任务更新相关文档 |
| tests | 独立验收依据 | 真实证据 | 单元、集成、契约、端到端 |
| .agents/rules | 局部协作约束 | 减少上下文 | 按需读取，不全部注入 |

```mermaid
flowchart TD
    CLI[CLI Adapter] --> APP[TaskService / Application]
    APP --> DOM[Task / Domain]
    APP --> PORT[Repository Port]
    SQL[SQLite Repository] --> PORT
    SQL --> DOM
    ROOT[Composition Root] --> CLI
    ROOT --> SQL
```

Arrows show source dependencies. Domain imports neither application nor adapters.

## 如何把模板变成自己的业务

1. 先验证原样例；保留可运行基线。
2. 将你的真实需求填写到 docs/business 与 docs/requirements，用证据区分事实/假设。
3. 根据业务决定架构是否仍需 A2；记录 ADR，不因采用模板而强制保留不必要的抽象。
4. 更新契约，建立 Txxx 任务，写可执行验收案例。
5. 让 AI 先设计后实现；每次只读当前任务所需文档，不全量加载。
6. 完成替换时同步更新 package、脚本、测试、README、契约及 README 中的运行命令。不得保留错误示例或无效测试。

## 工程学习路径

- [业务规则](docs/business/task-lifecycle.md)
- [需求](docs/requirements/REQ-001.md)
- [架构](docs/architecture/overview.md)
- [ADR](docs/adr/ADR-001.md)
- [契约](docs/contracts/task-lifecycle.json)
- [技术画像](docs/technology/python.md)
- [任务](docs/tasks/T001.md)
- [测试策略](docs/testing/strategy.md)
- [运行维护](docs/operations/runbook.md)
- [技术债](docs/technical-debt/README.md)

See AGENTS.md for AI collaboration. This starter is not production security or distributed-systems infrastructure.
