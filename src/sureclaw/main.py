"""
SureClaw主入口 - 启动SureClaw办公自动化助手
"""

import asyncio
import sys
from pathlib import Path

# 确保可以导入sureclaw模块
sys.path.insert(0, str(Path(__file__).parent))

from sureclaw.integration import create_sureclaw_loop, get_sureclaw_help
from nanobot.cli.commands import app
from nanobot.config.paths import get_workspace_path
from nanobot.config.loader import load_config
from nanobot.bus.queue import MessageBus
from nanobot.providers.registry import get_provider
from nanobot.session.manager import SessionManager
from nanobot.cron.service import CronService

async def start_sureclaw():
    """启动SureClaw办公自动化助手"""
    
    print("🏢 SureClaw - 轻量级可靠办公自动化助手")
    print("=" * 50)
    
    try:
        # 1. 加载配置
        print("📋 正在加载配置...")
        config = load_config()
        workspace = get_workspace_path()
        
        # 2. 创建消息总线
        print("📡 正在创建消息总线...")
        bus = MessageBus()
        
        # 3. 创建LLM提供商
        print("🧠 正在创建AI提供商...")
        provider_name = config.agents.defaults.provider or "openrouter"
        provider = get_provider(provider_name, config)
        
        # 4. 创建会话管理器
        print("💬 正在创建会话管理器...")
        session_manager = SessionManager(workspace)
        
        # 5. 创建定时任务服务
        cron_service = None
        if config.cron and config.cron.enabled:
            print("⏰ 正在创建定时任务服务...")
            cron_service = CronService(config.cron)
        
        # 6. 创建SureClaw AgentLoop
        print("🚀 正在创建SureClaw AgentLoop...")
        agent_loop = create_sureclaw_loop(
            bus=bus,
            provider=provider,
            workspace=workspace,
            model=config.agents.defaults.model,
            max_iterations=config.agents.defaults.max_iterations,
            context_window_tokens=config.agents.defaults.context_window_tokens,
            brave_api_key=config.providers.brave.api_key,
            web_proxy=config.web_proxy,
            exec_config=config.exec_tool,
            cron_service=cron_service,
            restrict_to_workspace=config.restrict_to_workspace,
            session_manager=session_manager,
            mcp_servers=config.mcp_servers,
            channels_config=config.channels
        )
        
        print("\n✅ SureClaw初始化完成！")
        print(f"📁 工作目录: {workspace}")
        print(f"🤖 AI提供商: {provider_name}")
        print(f"📊 模型: {config.agents.defaults.model}")
        
        # 7. 显示帮助信息
        print("\n" + "=" * 50)
        print("🎯 SureClaw已准备就绪！")
        print("💡 可用命令:")
        print("  • sureclaw agent     - 启动交互式办公助手")
        print("  • sureclaw gateway   - 启动多渠道网关")
        print("  • sureclaw --help    - 查看所有命令")
        print("\n🔧 专业办公工具已加载:")
        print("  • office_file_safety_check     - 文件安全检查")
        print("  • office_workflow_validator    - 业务流程验证")
        print("  • office_rollback              - 操作回滚")
        print("  • office_audit                 - 审计监控")
        
        return agent_loop
        
    except Exception as e:
        print(f"❌ SureClaw初始化失败: {e}")
        raise

# 创建SureClaw CLI命令
def sureclaw_main():
    """SureClaw主入口函数"""
    try:
        # 显示帮助信息
        print(get_sureclaw_help())
        
        # 调用nanobot的CLI，但使用SureClaw配置
        # 这里可以扩展CLI命令，添加SureClaw特有的功能
        app()
        
    except KeyboardInterrupt:
        print("\n👋 SureClaw已退出")
    except Exception as e:
        print(f"❌ SureClaw运行错误: {e}")
        sys.exit(1)

if __name__ == "__main__":
    sureclaw_main()