"""
测试进化引擎
"""
import pytest
import tempfile
from pathlib import Path
from agent_evolution import EvolutionEngine


@pytest.fixture
def temp_workspace():
    with tempfile.TemporaryDirectory() as tmpdir:
        yield tmpdir


def test_engine_initialization(temp_workspace):
    """测试引擎初始化"""
    engine = EvolutionEngine(workspace=temp_workspace)
    assert engine.workspace.exists()
    assert (engine.workspace / "memory").exists()
    assert (engine.workspace / "skills").exists()


def test_enable_features(temp_workspace):
    """测试启用功能"""
    engine = EvolutionEngine(workspace=temp_workspace)
    
    engine.enable_self_modification()
    assert engine._self_modification_enabled
    
    engine.enable_skill_learning()
    assert engine._skill_learning_enabled
    
    engine.enable_memory_compression()
    assert engine._memory_compression_enabled


def test_record_correction(temp_workspace):
    """测试记录修正"""
    engine = EvolutionEngine(workspace=temp_workspace)
    engine.enable_memory_compression()
    
    engine.record_correction(
        error="API timeout",
        correction="Add retry logic",
        context={"api": "openai"}
    )
    
    corrections_file = engine.workspace / "memory" / "corrections.md"
    assert corrections_file.exists()
    content = corrections_file.read_text()
    assert "API timeout" in content
    assert "Add retry logic" in content


def test_create_skill(temp_workspace):
    """测试创建技能"""
    engine = EvolutionEngine(workspace=temp_workspace)
    engine.enable_skill_learning()
    
    skill_id = engine.create_skill(
        name="test-skill",
        description="A test skill",
        code="def test(): pass",
        tags=["test"]
    )
    
    assert skill_id is not None
    skill = engine.get_skill("test-skill")
    assert skill is not None
    assert skill["name"] == "test-skill"


def test_list_skills(temp_workspace):
    """测试列出技能"""
    engine = EvolutionEngine(workspace=temp_workspace)
    engine.enable_skill_learning()
    
    engine.create_skill("skill1", "desc1", "code1", ["tag1"])
    engine.create_skill("skill2", "desc2", "code2", ["tag1", "tag2"])
    
    all_skills = engine.list_skills()
    assert len(all_skills) == 2
    
    tag1_skills = engine.list_skills(tag="tag1")
    assert len(tag1_skills) == 2


def test_compress_memory(temp_workspace):
    """测试记忆压缩"""
    engine = EvolutionEngine(workspace=temp_workspace)
    engine.enable_memory_compression()
    
    # 添加大量内容
    memory_file = engine.workspace / "memory" / "memory.md"
    content = "# Main Memory\n" + "\n".join([f"Line {i}" for i in range(200)])
    memory_file.write_text(content)
    
    stats = engine.compress_memory(threshold=100)
    assert stats["status"] == "compressed"
    assert stats["compressed_lines"] < stats["original_lines"]


def test_get_stats(temp_workspace):
    """测试获取统计"""
    engine = EvolutionEngine(workspace=temp_workspace)
    engine.enable_skill_learning()
    engine.enable_memory_compression()
    
    engine.create_skill("skill1", "desc", "code", ["tag"])
    engine.record_correction("error", "fix", {})
    
    stats = engine.get_stats()
    assert "memory" in stats
    assert "skills" in stats
    assert "modifications" in stats
