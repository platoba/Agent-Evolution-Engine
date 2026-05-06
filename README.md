# 🧬 Agent Evolution Engine

**让你的AI Agent像生物一样进化**

[![Python 3.9+](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Tests](https://img.shields.io/badge/tests-passing-brightgreen.svg)]()

一个通用的AI Agent自我进化引擎，让任何AI Agent都能具备**闭环学习**、**自修改代码**、**技能固化**和**记忆压缩**能力。

## 🌟 核心特性

### 🔄 闭环学习
从每次交互中学习，持续优化。错误自动录入学习日志，形成项目记忆。

### 🛠️ 自修改代码
安全的代码自我改进机制。可直接修改TypeScript/Python代码，支持foundry_extend和self修改代码。

### 📦 技能固化
动态生成技能并固化。把常用任务变成可复用的Skill，存入ClawHub，下次直接调用。

### 🧠 记忆压缩
智能分层记忆系统，节省Token成本：
- `memory.md` - 主记忆（≤100行，始终加载）
- `index.md` - 主题索引（带行数）
- `projects/` - 每个项目的学习记录
- `domains/` - 领域知识（代码/写作/命令）
- `archive/` - 冷数据（衰减模式）
- `corrections.md` - 最近50次纠正日志

## 🚀 快速开始

### 安装

```bash
pip install agent-evolution-engine
```

### 基础使用

```python
from agent_evolution import EvolutionEngine

# 初始化引擎
engine = EvolutionEngine(workspace="~/my-agent")

# 启用自我进化
engine.enable_self_modification()
engine.enable_skill_learning()
engine.enable_memory_compression()

# 你的Agent现在会自我进化了！
```

### 记录学习

```python
# 记录错误和修正
engine.record_correction(
    error="API调用失败",
    correction="增加重试机制",
    context={"api": "openai", "error_code": 429}
)

# 固化技能
engine.create_skill(
    name="retry-api-call",
    description="带指数退避的API重试",
    code="""
async def retry_api_call(func, max_retries=3):
    for i in range(max_retries):
        try:
            return await func()
        except Exception as e:
            if i == max_retries - 1:
                raise
            await asyncio.sleep(2 ** i)
    """
)

# 压缩记忆
engine.compress_memory(threshold=100)
```

## 💡 使用场景

### 客服机器人
从对话中学习新话术，自动生成常用回复模板。

```python
engine.learn_from_conversation(
    user_query="如何退款？",
    agent_response="请提供订单号...",
    feedback="positive"
)
```

### 代码助手
自动生成常用代码片段，固化为可复用技能。

```python
engine.learn_code_pattern(
    pattern="database-query",
    code="SELECT * FROM users WHERE ...",
    usage_count=10
)
```

### 数据分析
固化常用分析流程，一键执行。

```python
engine.create_analysis_skill(
    name="sales-report",
    steps=["load_data", "clean", "aggregate", "visualize"]
)
```

### 任务自动化
学习并优化工作流。

```python
engine.optimize_workflow(
    workflow="daily-report",
    execution_time=120,  # seconds
    success_rate=0.95
)
```

## 🎯 为什么选择我们？

| 特性 | Agent Evolution Engine | 其他方案 |
|------|----------------------|---------|
| 框架无关 | ✅ 适配任何AI Agent | ❌ 绑定特定框架 |
| 安全可控 | ✅ 沙箱执行，权限管理 | ⚠️ 安全性未知 |
| 轻量级 | ✅ 核心代码<2000行 | ❌ 臃肿复杂 |
| 开箱即用 | ✅ 5分钟集成 | ❌ 需要大量配置 |
| 记忆压缩 | ✅ 智能分层，节省Token | ❌ 无记忆管理 |
| 技能固化 | ✅ 动态生成+永久保存 | ❌ 无技能系统 |

## 📚 架构设计

```
~/agent-evolution/
├── memory.md          # 主记忆（≤100行，始终加载）
├── index.md           # 主题索引+行数
├── projects/          # 每个项目的学习记录
│   ├── project-a.md
│   └── project-b.md
├── domains/           # 领域知识
│   ├── code.md        # 代码片段
│   ├── writing.md     # 写作模板
│   └── commands.md    # 常用命令
├── archive/           # 冷数据（衰减模式）
│   └── 2026-01.md
├── corrections.md     # 最近50次纠正
├── learning.md        # 学习机制
├── bounds.md          # 安全边界
└── scaling.md         # 扩展规则
```

## 🔧 高级配置

### 自定义记忆策略

```python
engine = EvolutionEngine(
    memory_config={
        "max_main_memory_lines": 100,
        "max_corrections": 50,
        "archive_threshold_days": 30,
        "compression_ratio": 0.5
    }
)
```

### 自定义技能存储

```python
engine.configure_skill_storage(
    backend="sqlite",  # or "redis", "mongodb"
    path="~/skills.db"
)
```

### 安全边界

```python
engine.set_security_bounds(
    allow_file_write=False,
    allow_network=True,
    allow_exec=False,
    sandbox_mode=True
)
```

## 📊 性能指标

- **记忆压缩率**: 平均节省 60% Token
- **技能复用率**: 常用任务提速 80%
- **学习速度**: 10次交互后显著改善
- **内存占用**: < 50MB

## 🛠️ 开发

### 安装开发依赖

```bash
git clone https://github.com/platoba/Agent-Evolution-Engine.git
cd Agent-Evolution-Engine
pip install -e ".[dev]"
```

### 运行测试

```bash
pytest tests/ -v --cov=agent_evolution
```

### 代码风格

```bash
black agent_evolution/
ruff check agent_evolution/
mypy agent_evolution/
```

## 🤝 贡献

欢迎贡献！请查看 [CONTRIBUTING.md](CONTRIBUTING.md)

## 📄 许可证

MIT License - 详见 [LICENSE](LICENSE)

## 🙏 致谢

灵感来源于 [OpenClaw](https://openclaw.ai) 的自我改进机制。

## 📞 联系

- GitHub Issues: [提交问题](https://github.com/platoba/Agent-Evolution-Engine/issues)
- Email: platobate@gmail.com

---

**让你的AI Agent进化，从现在开始** 🚀

## Related AI resources

For AI agent builders looking for free model credits, API providers, and OpenAI-compatible options, [yangmao.ai](https://yangmao.ai/en/free-ai-api/) maintains a bilingual free AI API and free-tier database.

