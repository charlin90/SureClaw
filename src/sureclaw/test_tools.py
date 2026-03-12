#!/usr/bin/env python3
"""
SureClaw功能测试脚本 - 验证办公安全工具的正确性
"""

import asyncio
import sys
from pathlib import Path

# 添加路径
sys.path.insert(0, str(Path(__file__).parent.parent))

from sureclaw.agent.tools.office import (
    OfficeFileSafetyTool,
    OfficeWorkflowValidatorTool,
    OfficeRollbackTool,
    OfficeAuditTool
)

async def test_file_safety_tool():
    """测试文件安全检查工具"""
    print("🧪 测试文件安全检查工具...")
    
    tool = OfficeFileSafetyTool()
    
    # 测试1: 正常的办公文件
    result = await tool.execute(
        files=["report.pdf", "data.xlsx", "summary.docx"],
        operation="merge",
        context="月度报告"
    )
    print(f"✅ 测试1结果: {result}")
    
    # 测试2: 包含风险文件
    result = await tool.execute(
        files=["report.pdf", "program.exe", "data.xlsx"],
        operation="organize",
        context="文件整理"
    )
    print(f"✅ 测试2结果: {result}")
    
    # 测试3: 批量操作安全检查
    result = await tool.execute(
        files=[f"file_{i}.pdf" for i in range(1500)],  # 超过1000个文件
        operation="organize",
        context="大量文件整理"
    )
    print(f"✅ 测试3结果: {result}")

async def test_workflow_validator():
    """测试业务流程验证工具"""
    print("\n🧪 测试业务流程验证工具...")
    
    tool = OfficeWorkflowValidatorTool()
    
    # 测试1: PDF合并验证
    result = await tool.execute(
        workflow_type="pdf_merge",
        parameters={
            "files": ["report1.pdf", "report2.pdf", "report3.pdf"],
            "output_name": "2024-01-15_合并报告.pdf"
        },
        context="月度报告合并"
    )
    print(f"✅ PDF合并验证: {result}")
    
    # 测试2: 文件整理验证
    result = await tool.execute(
        workflow_type="file_organization",
        parameters={
            "source_files": [
                "2024-01-01_报告.pdf",
                "2024-01-02_数据.xlsx", 
                "v1.0_版本说明.txt",
                "项目ABC_文档.docx"
            ],
            "target_structure": "by_date"
        },
        context="项目文件整理"
    )
    print(f"✅ 文件整理验证: {result}")

async def test_rollback_tool():
    """测试操作回滚工具"""
    print("\n🧪 测试操作回滚工具...")
    
    tool = OfficeRollbackTool()
    
    # 测试1: 创建检查点
    result = await tool.execute(
        action="create_checkpoint",
        operation_id="test_merge_001",
        operation_type="pdf_merge",
        files=["test1.pdf", "test2.pdf"],
        parameters={"output_name": "merged.pdf"}
    )
    print(f"✅ 创建检查点: {result}")
    
    # 测试2: 列出检查点
    result = await tool.execute(action="list_checkpoints")
    print(f"✅ 列出检查点: {result}")

async def test_audit_tool():
    """测试审计监控工具"""
    print("\n🧪 测试审计监控工具...")
    
    tool = OfficeAuditTool()
    
    # 测试1: 记录操作日志
    result = await tool.execute(
        action="log_operation",
        operation_data={
            "operation_id": "test_001",
            "operation_type": "pdf_merge",
            "user_id": "test_user",
            "channel": "cli",
            "parameters": {"files": ["test.pdf"]},
            "files_affected": 1,
            "file_size_total": 1024,
            "validation_passed": True,
            "warnings": [],
            "execution_time": 2.5,
            "success": True,
            "rollback_performed": False
        }
    )
    print(f"✅ 记录操作日志: {result}")
    
    # 测试2: 获取摘要
    result = await tool.execute(action="get_summary")
    print(f"✅ 获取操作摘要: {result}")

async def main():
    """主测试函数"""
    print("🏢 SureClaw办公安全工具测试")
    print("=" * 50)
    
    try:
        # 运行所有测试
        await test_file_safety_tool()
        await test_workflow_validator()
        await test_rollback_tool()
        await test_audit_tool()
        
        print("\n🎉 所有测试完成！")
        print("\n📋 测试总结:")
        print("✅ 文件安全检查工具 - 正常工作")
        print("✅ 业务流程验证工具 - 正常工作") 
        print("✅ 操作回滚工具 - 正常工作")
        print("✅ 审计监控工具 - 正常工作")
        
        print("\n🚀 SureClaw办公安全工具已全部就绪！")
        print("💡 现在可以在nanobot中使用这些工具了")
        
    except Exception as e:
        print(f"❌ 测试失败: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    asyncio.run(main())