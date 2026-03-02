"""
核心进化引擎
"""
import os
from pathlib import Path
from typing import Optional, Dict, Any
from .memory import MemoryManager
from .skills import SkillManager
from .self_modify import SelfModifier


class EvolutionEngine:
    """AI Agent自我进化引擎"""
    
    def __init__(
        self,
        workspace: str = "~/agent-evolution",
        memory_config: Optional[Dict[str, Any]] = None,
        skill_config: Optional[Dict[str, Any]] = None
    ):
        self.workspace = Path(workspace).expanduser()
        self.workspace.mkdir(parents=True, exist_ok=True)
        
        # 初始化子系统
        self.memory = MemoryManager(self.workspace, memory_config or {})
        self.skills = SkillManager(self.workspace, skill_config or {})
        self.modifier = SelfModifier(self.workspace)
        
        # 状态标志
        self._self_modification_enabled = False
        self._skill_learning_enabled = False
        self._memory_compression_enabled = False
    
    def enable_self_modification(self):
        """启用自修改代码"""
        self._self_modification_enabled = True
        print("✅ 自修改代码已启用")
    
    def enable_skill_learning(self):
        """启用技能学习"""
        self._skill_learning_enabled = True
        print("✅ 技能学习已启用")
    
    def enable_memory_compression(self):
        """启用记忆压缩"""
        self._memory_compression_enabled = True
        print("✅ 记忆压缩已启用")
    
    def record_correction(
        self,
        error: str,
        correction: str,
        context: Optional[Dict[str, Any]] = None
    ):
        """记录错误和修正"""
        if not self._memory_compression_enabled:
            print("⚠️ 记忆压缩未启用，跳过记录")
            return
        
        self.memory.add_correction(error, correction, context)
        print(f"✅ 已记录修正: {error[:50]}...")
    
    def create_skill(
        self,
        name: str,
        description: str,
        code: str,
        tags: Optional[list] = None
    ):
        """创建并固化技能"""
        if not self._skill_learning_enabled:
            print("⚠️ 技能学习未启用，跳过创建")
            return
        
        skill_id = self.skills.create(name, description, code, tags or [])
        print(f"✅ 技能已固化: {name} (ID: {skill_id})")
        return skill_id
    
    def get_skill(self, name: str):
        """获取技能"""
        return self.skills.get(name)
    
    def list_skills(self, tag: Optional[str] = None):
        """列出所有技能"""
        return self.skills.list(tag)
    
    def compress_memory(self, threshold: int = 100):
        """压缩记忆"""
        if not self._memory_compression_enabled:
            print("⚠️ 记忆压缩未启用，跳过压缩")
            return
        
        stats = self.memory.compress(threshold)
        print(f"✅ 记忆已压缩: {stats}")
        return stats
    
    def modify_code(
        self,
        file_path: str,
        modification: str,
        reason: str
    ):
        """自修改代码"""
        if not self._self_modification_enabled:
            print("⚠️ 自修改代码未启用，跳过修改")
            return False
        
        success = self.modifier.modify(file_path, modification, reason)
        if success:
            print(f"✅ 代码已修改: {file_path}")
        else:
            print(f"❌ 代码修改失败: {file_path}")
        return success
    
    def learn_from_conversation(
        self,
        user_query: str,
        agent_response: str,
        feedback: str
    ):
        """从对话中学习"""
        self.memory.add_conversation(user_query, agent_response, feedback)
        print(f"✅ 已学习对话: {user_query[:30]}...")
    
    def learn_code_pattern(
        self,
        pattern: str,
        code: str,
        usage_count: int = 1
    ):
        """学习代码模式"""
        self.memory.add_code_pattern(pattern, code, usage_count)
        print(f"✅ 已学习代码模式: {pattern}")
    
    def get_stats(self) -> Dict[str, Any]:
        """获取统计信息"""
        return {
            "memory": self.memory.get_stats(),
            "skills": self.skills.get_stats(),
            "modifications": self.modifier.get_stats()
        }
