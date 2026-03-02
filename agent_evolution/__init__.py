"""
Agent Evolution Engine - 让你的AI Agent像生物一样进化

核心功能：
- 闭环学习
- 自修改代码
- 技能固化
- 记忆压缩
"""

from .engine import EvolutionEngine
from .memory import MemoryManager
from .skills import SkillManager
from .self_modify import SelfModifier

__version__ = "1.0.0"
__all__ = ["EvolutionEngine", "MemoryManager", "SkillManager", "SelfModifier"]
