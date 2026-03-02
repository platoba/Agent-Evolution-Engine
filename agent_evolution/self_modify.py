"""
自修改代码引擎
"""
import ast
import os
from pathlib import Path
from datetime import datetime
from typing import Dict, Any, List


class SelfModifier:
    """自修改代码引擎"""
    
    def __init__(self, workspace: Path):
        self.workspace = workspace
        self.modifications_log = workspace / "modifications.log"
        self.modifications_log.touch()
    
    def modify(
        self,
        file_path: str,
        modification: str,
        reason: str
    ) -> bool:
        """修改代码"""
        try:
            file_path = Path(file_path).expanduser()
            
            if not file_path.exists():
                print(f"❌ 文件不存在: {file_path}")
                return False
            
            # 读取原始代码
            original_code = file_path.read_text()
            
            # 验证语法
            try:
                ast.parse(original_code)
            except SyntaxError as e:
                print(f"❌ 原始代码语法错误: {e}")
                return False
            
            # 应用修改（这里简化处理，实际应该用AST转换）
            modified_code = self._apply_modification(original_code, modification)
            
            # 验证修改后的代码
            try:
                ast.parse(modified_code)
            except SyntaxError as e:
                print(f"❌ 修改后代码语法错误: {e}")
                return False
            
            # 备份原始文件
            backup_path = file_path.with_suffix(file_path.suffix + ".bak")
            backup_path.write_text(original_code)
            
            # 写入修改
            file_path.write_text(modified_code)
            
            # 记录日志
            self._log_modification(file_path, reason, original_code, modified_code)
            
            return True
            
        except Exception as e:
            print(f"❌ 修改失败: {e}")
            return False
    
    def _apply_modification(self, original: str, modification: str) -> str:
        """应用修改（简化版）"""
        # 实际应该用AST转换，这里简化为字符串替换
        return original + "\n\n# Auto-generated modification\n" + modification
    
    def _log_modification(
        self,
        file_path: Path,
        reason: str,
        original: str,
        modified: str
    ):
        """记录修改日志"""
        log_entry = f"\n{'='*80}\n"
        log_entry += f"Timestamp: {datetime.now().isoformat()}\n"
        log_entry += f"File: {file_path}\n"
        log_entry += f"Reason: {reason}\n"
        log_entry += f"Original lines: {len(original.split(chr(10)))}\n"
        log_entry += f"Modified lines: {len(modified.split(chr(10)))}\n"
        log_entry += f"{'='*80}\n"
        
        with open(self.modifications_log, "a") as f:
            f.write(log_entry)
    
    def get_stats(self) -> Dict[str, Any]:
        """获取统计信息"""
        if not self.modifications_log.exists():
            return {"total_modifications": 0}
        
        content = self.modifications_log.read_text()
        modifications = content.split("="*80)
        
        return {
            "total_modifications": len([m for m in modifications if m.strip()]),
            "log_size_kb": self.modifications_log.stat().st_size / 1024
        }
