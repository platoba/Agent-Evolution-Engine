"""
分层记忆管理系统
"""
import json
from pathlib import Path
from datetime import datetime
from typing import Dict, Any, List, Optional


class MemoryManager:
    """分层记忆管理器"""
    
    def __init__(self, workspace: Path, config: Dict[str, Any]):
        self.workspace = workspace
        self.config = {
            "max_main_memory_lines": 100,
            "max_corrections": 50,
            "archive_threshold_days": 30,
            "compression_ratio": 0.5,
            **config
        }
        
        # 创建目录结构
        self.memory_dir = workspace / "memory"
        self.memory_dir.mkdir(exist_ok=True)
        (self.memory_dir / "projects").mkdir(exist_ok=True)
        (self.memory_dir / "domains").mkdir(exist_ok=True)
        (self.memory_dir / "archive").mkdir(exist_ok=True)
        
        # 初始化文件
        self.main_memory = self.memory_dir / "memory.md"
        self.index_file = self.memory_dir / "index.md"
        self.corrections_file = self.memory_dir / "corrections.md"
        
        self._init_files()
    
    def _init_files(self):
        """初始化记忆文件"""
        if not self.main_memory.exists():
            self.main_memory.write_text("# 主记忆\n\n")
        
        if not self.index_file.exists():
            self.index_file.write_text("# 记忆索引\n\n")
        
        if not self.corrections_file.exists():
            self.corrections_file.write_text("# 修正日志\n\n")
    
    def add_correction(
        self,
        error: str,
        correction: str,
        context: Optional[Dict[str, Any]] = None
    ):
        """添加修正记录"""
        timestamp = datetime.now().isoformat()
        entry = f"\n## {timestamp}\n"
        entry += f"**错误**: {error}\n"
        entry += f"**修正**: {correction}\n"
        if context:
            entry += f"**上下文**: {json.dumps(context, ensure_ascii=False)}\n"
        
        # 读取现有修正
        corrections = self.corrections_file.read_text()
        entries = corrections.split("\n## ")[1:]  # 跳过标题
        
        # 保持最近N条
        max_corrections = self.config["max_corrections"]
        if len(entries) >= max_corrections:
            entries = entries[-(max_corrections-1):]
        
        # 写回
        new_content = "# 修正日志\n" + "\n## ".join(entries) + entry
        self.corrections_file.write_text(new_content)
    
    def add_conversation(
        self,
        user_query: str,
        agent_response: str,
        feedback: str
    ):
        """添加对话学习"""
        domain_file = self.memory_dir / "domains" / "conversations.md"
        
        if not domain_file.exists():
            domain_file.write_text("# 对话学习\n\n")
        
        entry = f"\n## {datetime.now().isoformat()}\n"
        entry += f"**用户**: {user_query}\n"
        entry += f"**回复**: {agent_response}\n"
        entry += f"**反馈**: {feedback}\n"
        
        content = domain_file.read_text()
        domain_file.write_text(content + entry)
    
    def add_code_pattern(
        self,
        pattern: str,
        code: str,
        usage_count: int
    ):
        """添加代码模式"""
        code_file = self.memory_dir / "domains" / "code.md"
        
        if not code_file.exists():
            code_file.write_text("# 代码模式\n\n")
        
        entry = f"\n## {pattern}\n"
        entry += f"**使用次数**: {usage_count}\n"
        entry += f"```python\n{code}\n```\n"
        
        content = code_file.read_text()
        code_file.write_text(content + entry)
    
    def compress(self, threshold: int) -> Dict[str, Any]:
        """压缩记忆"""
        main_content = self.main_memory.read_text()
        lines = main_content.split("\n")
        
        if len(lines) <= threshold:
            return {"status": "no_compression_needed", "lines": len(lines)}
        
        # 简单压缩：保留最近的内容
        keep_lines = int(threshold * self.config["compression_ratio"])
        compressed = "\n".join(lines[:1] + lines[-keep_lines:])
        
        # 归档旧内容
        archive_file = self.memory_dir / "archive" / f"{datetime.now().strftime('%Y-%m')}.md"
        archive_content = "\n".join(lines[1:-keep_lines])
        
        if archive_file.exists():
            archive_file.write_text(archive_file.read_text() + "\n\n" + archive_content)
        else:
            archive_file.write_text(f"# 归档 {datetime.now().strftime('%Y-%m')}\n\n" + archive_content)
        
        self.main_memory.write_text(compressed)
        
        return {
            "status": "compressed",
            "original_lines": len(lines),
            "compressed_lines": len(compressed.split("\n")),
            "archived_lines": len(archive_content.split("\n"))
        }
    
    def get_stats(self) -> Dict[str, Any]:
        """获取统计信息"""
        return {
            "main_memory_lines": len(self.main_memory.read_text().split("\n")),
            "corrections_count": len(self.corrections_file.read_text().split("\n## ")) - 1,
            "projects_count": len(list((self.memory_dir / "projects").glob("*.md"))),
            "domains_count": len(list((self.memory_dir / "domains").glob("*.md"))),
            "archive_count": len(list((self.memory_dir / "archive").glob("*.md")))
        }
