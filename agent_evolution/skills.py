"""
技能固化系统
"""
import json
import hashlib
from pathlib import Path
from datetime import datetime
from typing import Dict, Any, List, Optional


class SkillManager:
    """技能管理器"""
    
    def __init__(self, workspace: Path, config: Dict[str, Any]):
        self.workspace = workspace
        self.config = config
        
        # 创建技能目录
        self.skills_dir = workspace / "skills"
        self.skills_dir.mkdir(exist_ok=True)
        
        # 技能索引
        self.index_file = self.skills_dir / "index.json"
        self._load_index()
    
    def _load_index(self):
        """加载技能索引"""
        if self.index_file.exists():
            self.index = json.loads(self.index_file.read_text())
        else:
            self.index = {"skills": {}, "tags": {}}
            self._save_index()
    
    def _save_index(self):
        """保存技能索引"""
        self.index_file.write_text(json.dumps(self.index, indent=2, ensure_ascii=False))
    
    def create(
        self,
        name: str,
        description: str,
        code: str,
        tags: List[str]
    ) -> str:
        """创建技能"""
        # 生成技能ID
        skill_id = hashlib.md5(name.encode()).hexdigest()[:8]
        
        # 创建技能文件
        skill_file = self.skills_dir / f"{skill_id}.py"
        skill_file.write_text(code)
        
        # 更新索引
        self.index["skills"][skill_id] = {
            "name": name,
            "description": description,
            "file": str(skill_file),
            "tags": tags,
            "created_at": datetime.now().isoformat(),
            "usage_count": 0
        }
        
        # 更新标签索引
        for tag in tags:
            if tag not in self.index["tags"]:
                self.index["tags"][tag] = []
            self.index["tags"][tag].append(skill_id)
        
        self._save_index()
        return skill_id
    
    def get(self, name: str) -> Optional[Dict[str, Any]]:
        """获取技能"""
        for skill_id, skill in self.index["skills"].items():
            if skill["name"] == name:
                # 增加使用计数
                skill["usage_count"] += 1
                self._save_index()
                
                # 读取代码
                skill["code"] = Path(skill["file"]).read_text()
                return skill
        return None
    
    def list(self, tag: Optional[str] = None) -> List[Dict[str, Any]]:
        """列出技能"""
        if tag:
            skill_ids = self.index["tags"].get(tag, [])
            return [self.index["skills"][sid] for sid in skill_ids]
        return list(self.index["skills"].values())
    
    def delete(self, name: str) -> bool:
        """删除技能"""
        for skill_id, skill in list(self.index["skills"].items()):
            if skill["name"] == name:
                # 删除文件
                Path(skill["file"]).unlink(missing_ok=True)
                
                # 删除索引
                del self.index["skills"][skill_id]
                
                # 删除标签引用
                for tag in skill["tags"]:
                    if skill_id in self.index["tags"][tag]:
                        self.index["tags"][tag].remove(skill_id)
                
                self._save_index()
                return True
        return False
    
    def get_stats(self) -> Dict[str, Any]:
        """获取统计信息"""
        return {
            "total_skills": len(self.index["skills"]),
            "total_tags": len(self.index["tags"]),
            "most_used": sorted(
                self.index["skills"].items(),
                key=lambda x: x[1]["usage_count"],
                reverse=True
            )[:5]
        }
