"""
SureClaw办公自动化助手 - 启动脚本
直接运行此脚本即可启动SureClaw
"""

import sys
import asyncio
from pathlib import Path

# 添加当前目录到Python路径
sys.path.insert(0, str(Path(__file__).parent.parent))

def main():
    """SureClaw主入口函数"""
    
    print("🏢 SureClaw - 轻量级可靠办公自动化助手")
    print("=" * 50)
    
    try:
        # 导入SureClaw主模块
        from sureclaw.main import start_sureclaw
        from nanobot.cli.commands import app
        
        print("🚀 正在启动SureClaw...")
        
        # 显示帮助信息
        print("\n📋 可用命令:")
        print("  • sureclaw agent     - 启动交互式办公助手")
        print("  • sureclaw gateway   - 启动多渠道网关")
        print("  • sureclaw --help    - 查看所有命令")
        print("  • sureclaw sureclaw help - 查看SureClaw专用命令")
        
        print("\n🔧 专业办公工具:")
        print("  • office_file_safety_check     - 文件安全检查")
        print("  • office_workflow_validator    - 业务流程验证")
        print("  • office_rollback              - 操作回滚")
        print("  • office_audit                 - 审计监控")
        
        print("\n💡 使用示例:")
        print("  在对话中输入: office_file_safety_check({\"files\": [\"report.pdf\"], \"operation\": \"merge\"})")
        print("  或使用CLI: python -m sureclaw sureclaw help")
        
        # 启动nanobot CLI
        print("\n🎯 SureClaw已准备就绪！开始您的办公自动化之旅吧！\n")
        
        # 调用nanobot的CLI
        sys.argv = [sys.argv[0]] + sys.argv[1:] if len(sys.argv) > 1 else [sys.argv[0]]
        app()
        
    except KeyboardInterrupt:
        print("\n👋 SureClaw已退出")
    except Exception as e:
        print(f"❌ SureClaw启动失败: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

if __name__ == "__main__":
    main()