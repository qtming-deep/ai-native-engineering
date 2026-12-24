# A2 architecture
选择 DDD 风格的领域模型与 Clean Architecture 依赖规则，用小型任务生命周期说明复杂项目的可复用结构。
Domain: 不可变 Task、Status、状态转换。Application: TaskService 与 Repository port；注入时钟。Infrastructure: SQLite adapter，实现持久化及 CAS。Interfaces: CLI 输入输出。Composition root: scripts/run.py。
运行时 CLI → service → repository adapter；源代码依赖指向内层。Domain 不依赖 application 或 IO，adapter 实现内层契约。
变更任务规则时先更新业务契约和测试；变更存储先验证 repository contract；新增 Web 入口只加 adapter 与 composition。
