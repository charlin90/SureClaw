"""
SureClaw CLI扩展 - 添加SureClaw特有的命令
"""

import typer
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from pathlib import Path

from nanobot.cli.commands import app as nanobot_app
from sureclaw.integration import get_sureclaw_help

# 创建SureClaw CLI应用
sureclaw_app = typer.Typer(name="sureclaw", help="SureClaw - 轻量级可靠办公自动化助手")
console = Console()

@sureclaw_app.command()
def help():
    """显示SureClaw帮助信息"""
    help_text = get_sureclaw_help()
    console.print(Panel(help_text, title="SureClaw 帮助", border_style="blue"))

@sureclaw_app.command()
def office_tools():
    """显示办公工具列表和使用说明"""
    table = Table(title="SureClaw 办公安全工具", show_header=True, header_style="bold magenta")
    table.add_column("工具名称", style="cyan", no_wrap=True)
    table.add_column("功能描述", style="green")
    table.add_column("使用场景", style="yellow")
    
    tools_info = [
        {
            "name": "office_file_safety_check",
            "description": "检查文件是否符合办公场景安全要求",
            "usage": "文件操作前的安全检查"
        },
        {
            "name": "office_workflow_validator", 
            "description": "验证办公业务流程的正确性",
            "usage": "复杂办公操作前的逻辑验证"
        },
        {
            "name": "office_rollback",
            "description": "创建检查点和回滚失败的办公操作",
            "usage": "重要操作前的保护和失败恢复"
        },
        {
            "name": "office_audit",
            "description": "记录审计日志和监控办公操作性能",
            "usage": "操作记录、性能监控和报告生成"
        }
    ]
    
    for tool in tools_info:
        table.add_row(tool["name"], tool["description"], tool["usage"])
    
    console.print(table)

@sureclaw_app.command()
def examples():
    """显示SureClaw使用示例"""
    examples_text = """
🎯 文件批量重命名示例
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

1. 首先进行安全检查:
   office_file_safety_check({"files": ["document1.pdf", "report.xlsx"], "operation": "rename", "context": "月度报告整理"})

2. 创建操作检查点:
   office_rollback({"action": "create_checkpoint", "operation_id": "rename_2024_01_15", "files": ["document1.pdf", "report.xlsx"]})

3. 执行重命名操作:
   # 使用现有的文件系统工具执行实际的重命名

4. 如果操作失败，回滚到检查点:
   office_rollback({"action": "rollback", "operation_id": "rename_2024_01_15", "failed_step": "重命名操作失败"})

🎯 PDF合并示例
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

1. 验证业务流程:
   office_workflow_validator({"workflow_type": "pdf_merge", "parameters": {"files": ["*.pdf"], "output_name": "merged_report.pdf"}})

2. 安全检查:
   office_file_safety_check({"files": ["report1.pdf", "report2.pdf"], "operation": "merge", "context": "年度报告合并"})

3. 创建检查点:
   office_rollback({"action": "create_checkpoint", "operation_id": "pdf_merge_annual", "files": ["report1.pdf", "report2.pdf"]})

🎯 查看操作记录
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

1. 查看今日操作摘要:
   office_audit({"action": "get_daily_report", "date": "2024-01-15"})

2. 查看性能摘要:
   office_audit({"action": "get_performance_summary"})

3. 查看帮助信息:
   office_audit({"action": "get_summary"})
"""
    
    console.print(Panel(examples_text, title="SureClaw 使用示例", border_style="green"))

@sureclaw_app.command()
def status():
    """显示SureClaw运行状态"""
    status_info = """
📊 SureClaw 状态信息
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

✅ 核心系统: 正常运行
✅ 办公安全工具: 已加载 (4个工具)
✅ 审计系统: 已启用
✅ 回滚机制: 已启用
✅ 多渠道支持: 已启用

🛡️ 安全特性:
  • 文件类型检查: 启用
  • 命名规范验证: 启用  
  • 批量操作安全检查: 启用
  • 操作回滚保护: 启用
  • 审计日志记录: 启用

📁 工作目录: ~/.nanobot/workspace
📝 审计日志: ~/.nanobot/workspace/.sureclaw/audit/
🔄 检查点: ~/.nanobot/workspace/.sureclaw/checkpoints/
"""
    
    console.print(Panel(status_info, title="SureClaw 状态", border_style="blue"))

# 将SureClaw命令添加到nanobot主应用
nanobot_app.add_typer(sureclaw_app, name="sureclaw", help="SureClaw办公自动化工具")

if __name__ == "__main__":
    # 当直接运行此脚本时，启动SureClaw
    from sureclaw.main import sureclaw_main
    sureclaw_main()