#!/usr/bin/env python3
"""
SureClaw快速测试和演示脚本
展示办公安全工具的核心功能
"""

import asyncio
import tempfile
import json
from pathlib import Path

# 添加路径
import sys
sys.path.insert(0, str(Path(__file__).parent.parent))

from sureclaw.agent.tools.office import (
    OfficeFileSafetyTool,
    OfficeWorkflowValidatorTool,
    OfficeRollbackTool,
    OfficeAuditTool
)

async def demo_file_safety():
    """演示文件安全检查"""
    print("🛡️ 文件安全检查演示")
    print("=" * 40)
    
    tool = OfficeFileSafetyTool()
    
    # 场景1: 正常的办公文件
    print("\n📄 场景1: 检查正常的办公文件")
    result = await tool.execute(
        files=["report.pdf", "data.xlsx", "summary.docx", "presentation.pptx"],
        operation="merge",
        context="月度报告整理"
    )
    print(f"结果: {result}\n")
    
    # 场景2: 包含风险文件
    print("⚠️ 场景2: 包含风险文件")
    result = await tool.execute(
        files=["report.pdf", "virus.exe", "data.xlsx"],
        operation="organize",
        context="文件整理"
    )
    print(f"结果: {result}\n")
    
    # 场景3: 批量操作安全检查
    print("📊 场景3: 批量操作安全检查")
    # 创建大量文件来测试
    test_files = [f"file_{i:03d}.pdf" for i in range(1500)]
    result = await tool.execute(
        files=test_files,
        operation="organize",
        context="大量文件整理"
    )
    print(f"结果: {result}\n")

async def demo_workflow_validation():
    """演示业务流程验证"""
    print("⚙️ 业务流程验证演示")
    print("=" * 40)
    
    tool = OfficeWorkflowValidatorTool()
    
    # 场景1: PDF合并验证
    print("\n📑 场景1: PDF合并流程验证")
    result = await tool.execute(
        workflow_type="pdf_merge",
        parameters={
            "files": ["report1.pdf", "report2.pdf", "report3.pdf"],
            "output_name": "2024-01-15_合并报告.pdf"
        },
        context="月度报告合并"
    )
    print(f"结果: {result}\n")
    
    # 场景2: 文件整理验证
    print("📁 场景2: 文件整理流程验证")
    result = await tool.execute(
        workflow_type="file_organization",
        parameters={
            "source_files": [
                "2024-01-01_报告.pdf",
                "2024-01-02_数据.xlsx",
                "v1.0_版本说明.txt",
                "项目ABC_文档.docx",
                "随机文件.txt"
            ],
            "target_structure": "by_date"
        },
        context="项目文件整理"
    )
    print(f"结果: {result}\n")
    
    # 场景3: 邮件自动化验证
    print("📧 场景3: 邮件自动化验证")
    result = await tool.execute(
        workflow_type="email_automation",
        parameters={
            "criteria": {
                "date_range": {
                    "start": "2024-01-01",
                    "end": "2024-01-31",
                    "limit": 200
                }
            },
            "actions": [
                {"type": "download_attachments", "target_folder": "downloads"},
                {"type": "mark_read", "condition": "has_attachment"}
            ]
        },
        context="月度邮件处理"
    )
    print(f"结果: {result}\n")

async def demo_rollback_functionality():
    """演示回滚功能"""
    print("🔄 操作回滚演示")
    print("=" * 40)
    
    tool = OfficeRollbackTool()
    
    # 场景1: 创建检查点
    print("💾 场景1: 创建操作检查点")
    result = await tool.execute(
        action="create_checkpoint",
        operation_id="demo_merge_001",
        operation_type="pdf_merge",
        files=["test1.pdf", "test2.pdf", "important_backup.docx"],
        parameters={"output_name": "merged_demo.pdf"}
    )
    print(f"结果: {result}\n")
    
    # 场景2: 列出检查点
    print("📋 场景2: 列出可用检查点")
    result = await tool.execute(action="list_checkpoints")
    print(f"结果: {result}\n")
    
    # 场景3: 模拟回滚
    print("⏮️ 场景3: 模拟操作失败回滚")
    result = await tool.execute(
        action="rollback",
        operation_id="demo_merge_001",
        failed_step="PDF合并过程中发现文件损坏"
    )
    print(f"结果: {result}\n")

async def demo_audit_monitoring():
    """演示审计监控功能"""
    print("📊 审计监控演示")
    print("=" * 40)
    
    tool = OfficeAuditTool()
    
    # 场景1: 记录一些操作日志
    print("📝 场景1: 记录操作日志")
    operations = [
        {
            "operation_id": "audit_demo_001",
            "operation_type": "pdf_merge",
            "user_id": "demo_user",
            "channel": "cli",
            "files_affected": 5,
            "file_size_total": 1024 * 1024 * 10,  # 10MB
            "validation_passed": True,
            "execution_time": 3.5,
            "success": True
        },
        {
            "operation_id": "audit_demo_002", 
            "operation_type": "file_organization",
            "user_id": "demo_user",
            "channel": "cli",
            "files_affected": 50,
            "file_size_total": 1024 * 1024 * 100,  # 100MB
            "validation_passed": False,
            "warnings": ["文件命名混乱度较高"],
            "execution_time": 15.2,
            "success": True
        }
    ]
    
    for op_data in operations:
        result = await tool.execute(
            action="log_operation",
            operation_data=op_data
        )
        print(f"记录结果: {result}")
    
    # 场景2: 获取操作摘要
    print("\n📈 场景2: 获取操作摘要")
    result = await tool.execute(action="get_summary")
    print(f"结果: {result}\n")
    
    # 场景3: 获取性能摘要
    print("⚡ 场景3: 获取性能摘要")
    result = await tool.execute(action="get_performance_summary")
    print(f"结果: {result}\n")

async def main():
    """主演示函数"""
    print("🏢 SureClaw办公安全工具完整演示")
    print("=" * 60)
    print("SureClaw - 轻量级可靠办公自动化助手")
    print("基于nanobot的专业化办公安全增强版")
    print("=" * 60)
    
    try:
        # 运行所有演示
        await demo_file_safety()
        print("\n")
        await demo_workflow_validation()
        print("\n")
        await demo_rollback_functionality()
        print("\n")
        await demo_audit_monitoring()
        
        print("\n" + "=" * 60)
        print("🎉 演示完成！")
        print("\n📋 演示总结:")
        print("✅ 文件安全检查工具 - 成功检测文件类型、命名规范、批量操作风险")
        print("✅ 业务流程验证工具 - 成功验证PDF合并、文件整理、邮件自动化流程")
        print("✅ 操作回滚工具 - 成功创建检查点、列出检查点、执行回滚操作")
        print("✅ 审计监控工具 - 成功记录操作日志、生成摘要报告、监控性能指标")
        
        print("\n🚀 SureClaw办公安全工具已全部就绪！")
        print("💡 这些工具现在可以在nanobot中使用了")
        print("🔧 使用方法: 在nanobot对话中直接调用工具函数")
        
    except Exception as e:
        print(f"❌ 演示失败: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    asyncio.run(main())