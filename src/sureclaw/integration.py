"""
SureClaw启动集成脚本 - 将办公安全工具集成到nanobot中
"""

import asyncio
import sys
from pathlib import Path

# 添加当前目录到Python路径，确保可以导入sureclaw模块
sys.path.insert(0, str(Path(__file__).parent.parent))

from nanobot.agent.loop import AgentLoop
from nanobot.bus.queue import MessageBus
from nanobot.providers.base import LLMProvider
from nanobot.config.schema import Config

from sureclaw.agent.tools.office import (
    OfficeFileSafetyTool,
    OfficeWorkflowValidatorTool,
    OfficeRollbackTool,
    OfficeAuditTool
)

class SureClawAgentLoop(AgentLoop):
    """SureClaw专用的AgentLoop，集成办公安全工具"""
    
    def _register_default_tools(self) -> None:
        """注册默认工具，包括SureClaw办公安全工具"""
        # 1. 先注册nanobot的所有默认工具
        super()._register_default_tools()
        
        # 2. 添加SureClaw办公专用安全工具
        print("🚀 正在加载SureClaw办公安全工具...")
        
        # 文件安全检查工具
        self.tools.register(OfficeFileSafetyTool(workspace=self.workspace))
        print("✅ 文件安全检查工具已加载")
        
        # 业务流程验证工具
        self.tools.register(OfficeWorkflowValidatorTool(workspace=self.workspace))
        print("✅ 业务流程验证工具已加载")
        
        # 操作回滚工具
        self.tools.register(OfficeRollbackTool(workspace=self.workspace))
        print("✅ 操作回滚工具已加载")
        
        # 审计监控工具
        self.tools.register(OfficeAuditTool(workspace=self.workspace))
        print("✅ 审计监控工具已加载")
        
        print("🎉 SureClaw办公安全工具全部加载完成！")
        print("📋 可用工具:")
        for tool_name in self.tools.tool_names:
            if tool_name.startswith('office_'):
                print(f"  • {tool_name}")

def create_sureclaw_loop(
    bus: MessageBus,
    provider: LLMProvider,
    workspace: Path,
    model: str | None = None,
    max_iterations: int = 40,
    context_window_tokens: int = 65536,
    brave_api_key: str | None = None,
    web_proxy: str | None = None,
    exec_config=None,
    cron_service=None,
    restrict_to_workspace: bool = False,
    session_manager=None,
    mcp_servers=None,
    channels_config=None,
) -> SureClawAgentLoop:
    """创建SureClaw AgentLoop实例"""
    
    return SureClawAgentLoop(
        bus=bus,
        provider=provider,
        workspace=workspace,
        model=model,
        max_iterations=max_iterations,
        context_window_tokens=context_window_tokens,
        brave_api_key=brave_api_key,
        web_proxy=web_proxy,
        exec_config=exec_config,
        cron_service=cron_service,
        restrict_to_workspace=restrict_to_workspace,
        session_manager=session_manager,
        mcp_servers=mcp_servers,
        channels_config=channels_config,
    )

async def setup_sureclaw_tools(agent_loop: AgentLoop) -> None:
    """动态设置SureClaw工具（备用方法）"""
    print("🔧 正在动态设置SureClaw工具...")
    
    # 注册办公安全工具
    agent_loop.tools.register(OfficeFileSafetyTool(workspace=agent_loop.workspace))
    agent_loop.tools.register(OfficeWorkflowValidatorTool(workspace=agent_loop.workspace))
    agent_loop.tools.register(OfficeRollbackTool(workspace=agent_loop.workspace))
    agent_loop.tools.register(OfficeAuditTool(workspace=agent_loop.workspace))
    
    print("✅ SureClaw工具动态设置完成")

def get_sureclaw_help() -> str:
    """获取SureClaw工具使用帮助"""
    return """
🎯 SureClaw办公安全工具使用指南
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📁 文件安全检查工具 (office_file_safety_check)
  功能: 检查文件是否符合办公场景安全要求
  参数:
    • files: 文件路径列表
    • operation: 操作类型 (read/write/delete/rename/organize/merge)
    • context: 操作上下文
  示例:
    office_file_safety_check({"files": ["report.pdf", "data.xlsx"], "operation": "merge", "context": "月度报告"})

⚙️ 业务流程验证工具 (office_workflow_validator)
  功能: 验证办公业务流程的正确性
  参数:
    • workflow_type: 工作流类型 (pdf_merge/file_organization/email_automation/report_generation)
    • parameters: 工作流参数
    • context: 业务上下文
  示例:
    office_workflow_validator({"workflow_type": "pdf_merge", "parameters": {"files": ["*.pdf"], "output_name": "merged.pdf"}})

🔄 操作回滚工具 (office_rollback)
  功能: 创建检查点和回滚操作
  参数:
    • action: 操作类型 (create_checkpoint/rollback/list_checkpoints/cleanup)
    • operation_id: 操作ID
    • operation_type: 操作类型
    • files: 受影响的文件
  示例:
    office_rollback({"action": "create_checkpoint", "operation_id": "merge_001", "files": ["file1.pdf", "file2.pdf"]})

📊 审计监控工具 (office_audit)
  功能: 记录审计日志和监控性能
  参数:
    • action: 操作类型 (log_operation/get_summary/get_daily_report/get_performance_summary/cleanup_old_logs)
    • operation_data: 操作数据
    • date: 日期
  示例:
    office_audit({"action": "get_daily_report", "date": "2024-01-15"})

🚀 使用流程:
1. 在执行办公操作前，先使用安全检查工具验证
2. 使用业务流程验证工具确保操作逻辑正确
3. 创建操作检查点以便后续回滚
4. 执行具体操作
5. 使用审计工具记录和监控操作

💡 最佳实践:
• 所有批量操作前都必须进行安全检查
• 重要操作前先创建检查点
• 定期查看审计报告了解系统使用情况
• 根据安全检查结果调整操作参数
"""