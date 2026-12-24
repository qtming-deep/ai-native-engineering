# AI 原生软件工程

**人类主导、AI 加速、验证驱动。**

本项目基于 ASEM 智能体软件工程方法论，沉淀面向真实工程师的架构决策体系、软件生命周期、上下文工程、智能体协作与确定性验证规范。不绑定模型、框架、编程语言或 Agent Harness。

[English](README.md)

## 核心原则

- 人掌握业务、关键架构决策、风险、验收与责任。
- AI 参与研究、设计、实现、审查、测试与维护；不以 AI 自我评价替代证据。
- 根据复杂度选择 A1 简单模块化、A2 领域分层、A3 分布式架构。阶段升级不意味着强制重构。
- 需求、契约、ADR、任务、代码、测试与技术债可追溯。
- 版本匹配的技术知识按任务加载；不将所有规范注入提示词。
- 快速交付与长期维护并不矛盾，但不可延期安全、业务验收或必测失败。

## 阅读路径

1. [核心工程哲学](philosophy/principles.md)
2. [ASEM 工作方式](methodology/asem.md)
3. [架构决策指南](architecture/decision-guide.md)
4. [开发生命周期](lifecycle/workflow.md)
5. [上下文工程](context-engineering/knowledge.md)
6. [人机协作](agent-collaboration/roles.md)
7. [验证门禁](verification/quality-gates.md)
8. [工程规范](standards/engineering.md)
9. [标准工程模板](templates/project/README.md)
10. [任务管理系统示例](examples/task-management/README.md)

## 下载与实际使用

- [详细工程师手册：是什么、为什么、怎么做](guides/README.md)
- [Python A2 可运行工程](starters/python-a2/README.md)
- 初始化新的独立项目（不会覆盖已有目录）：

```sh
python scripts/init_project.py my-project --starter python-a2
cd my-project
python scripts/check.py
python scripts/run.py --db demo.db create T1 "编写契约" alice
```

## 当前版本

v0.2.0 本地候选版包含详细手册及可运行 Python A2 模板；不是生产级系统，尚未独立审查。Rust 等语言模板后续实现。执行 `python -m unittest discover -s tests -v` 可验证仓库结构与示例契约的一致性。
