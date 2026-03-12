#!/bin/bash
# SureClaw快速安装脚本
# 支持本地、Docker、云环境安装

set -e

echo "🏢 SureClaw - 轻量级可靠办公自动化助手"
echo "=================================================="

# 检测操作系统
OS="$(uname -s)"
case "$OS" in
    Linux*)     MACHINE=Linux;;
    Darwin*)    MACHINE=Mac;;
    CYGWIN*)    MACHINE=Cygwin;;
    MINGW*)     MACHINE=MinGw;;
    *)          MACHINE="UNKNOWN:$OS";;
esac

echo "检测到操作系统: $MACHINE"

# 检测Python版本
check_python() {
    if command -v python3 &> /dev/null; then
        PYTHON_CMD="python3"
        PYTHON_VERSION=$(python3 --version 2>&1 | awk '{print $2}')
    elif command -v python &> /dev/null; then
        PYTHON_CMD="python"
        PYTHON_VERSION=$(python --version 2>&1 | awk '{print $2}')
    else
        echo "❌ 未检测到Python，请先安装Python 3.11+"
        exit 1
    fi
    
    echo "Python版本: $PYTHON_VERSION"
    
    # 检查版本是否满足要求
    if [[ "$PYTHON_VERSION" < "3.11" ]]; then
        echo "⚠️  Python版本低于3.11，建议升级"
        read -p "是否继续安装？(y/N): " -n 1 -r
        echo
        if [[ ! $REPLY =~ ^[Yy]$ ]]; then
            exit 1
        fi
    fi
}

# 安装依赖
install_dependencies() {
    echo "📦 安装系统依赖..."
    
    case "$MACHINE" in
        Linux)
            if command -v apt-get &> /dev/null; then
                sudo apt-get update
                sudo apt-get install -y git curl
            elif command -v yum &> /dev/null; then
                sudo yum install -y git curl
            elif command -v dnf &> /dev/null; then
                sudo dnf install -y git curl
            fi
            ;;
        Mac)
            if ! command -v brew &> /dev/null; then
                echo "安装Homebrew..."
                /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
            fi
            brew install git curl
            ;;
        *)
            echo "⚠️  请手动安装git和curl"
            ;;
    esac
}

# 检查nanobot
check_nanobot() {
    echo "🔍 检查nanobot..."
    
    if [ -f "../requirements.txt" ] && [ -f "../setup.py" ]; then
        echo "✅ 检测到nanobot项目"
        
        # 尝试导入nanobot
        if $PYTHON_CMD -c "import nanobot" 2>/dev/null; then
            echo "✅ nanobot已安装"
        else
            echo "📥 安装nanobot..."
            cd ..
            pip install -e .
            cd sureclaw
        fi
    else
        echo "❌ 未检测到nanobot项目，请确保在正确的目录中"
        exit 1
    fi
}

# 安装SureClaw
install_sureclaw() {
    echo "🔧 安装SureClaw..."
    
    # 安装SureClaw包
    pip install -e .
    
    # 验证安装
    if $PYTHON_CMD -c "from sureclaw import __version__; print(f'✅ SureClaw {__version__} 安装成功')" 2>/dev/null; then
        echo "✅ SureClaw安装成功"
    else
        echo "❌ SureClaw安装失败"
        exit 1
    fi
}

# 运行测试
run_tests() {
    echo "🧪 运行安装测试..."
    
    # 基础导入测试
    $PYTHON_CMD -c "
from sureclaw.agent.tools.office import (
    OfficeFileSafetyTool,
    OfficeWorkflowValidatorTool,
    OfficeRollbackTool,
    OfficeAuditTool
)
print('✅ 所有工具导入成功')
"
    
    # 运行快速测试
    if [ -f "test_tools.py" ]; then
        echo "运行工具测试..."
        $PYTHON_CMD test_tools.py
    fi
}

# 配置系统服务
setup_systemd_service() {
    echo "🔧 配置系统服务..."
    
    sudo tee /etc/systemd/system/sureclaw.service > /dev/null <<EOF
[Unit]
Description=SureClaw Office Automation Assistant
After=network.target

[Service]
Type=simple
User=$USER
WorkingDirectory=$(pwd)
ExecStart=$PYTHON_CMD -m sureclaw
Restart=always
RestartSec=10
Environment=PYTHONPATH=$(pwd)/..

[Install]
WantedBy=multi-user.target
EOF

    sudo systemctl daemon-reload
    echo "✅ 系统服务配置完成"
    echo "使用: sudo systemctl enable sureclaw && sudo systemctl start sureclaw"
}

# Docker安装
docker_install() {
    echo "🐳 Docker安装模式..."
    
    # 创建Dockerfile
    cat > Dockerfile <<EOF
FROM python:3.11-slim

RUN apt-get update && apt-get install -y \\
    git \\
    curl \\
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

COPY . /app/
RUN pip install -e .

EXPOSE 8000

CMD ["python", "-m", "sureclaw"]
EOF

    # 构建镜像
    echo "构建Docker镜像..."
    docker build -t sureclaw:latest .
    
    echo "✅ Docker镜像构建完成"
    echo "运行: docker run -d --name sureclaw -p 8000:8000 sureclaw:latest"
}

# 云环境安装
cloud_install() {
    echo "☁️ 云环境安装..."
    
    case "$CLOUD_PROVIDER" in
        "aws")
            echo "AWS EC2安装..."
            # AWS特定的安装逻辑
            ;;
        "aliyun")
            echo "阿里云ECS安装..."
            # 阿里云特定的安装逻辑
            ;;
        "tencent")
            echo "腾讯云CVM安装..."
            # 腾讯云特定的安装逻辑
            ;;
        *)
            echo "通用云环境安装..."
            ;;
    esac
}

# 主安装流程
main() {
    echo "开始SureClaw安装..."
    
    # 解析命令行参数
    INSTALL_TYPE="local"
    SETUP_SERVICE=false
    CLOUD_PROVIDER=""
    
    while [[ $# -gt 0 ]]; do
        case $1 in
            --docker)
                INSTALL_TYPE="docker"
                shift
                ;;
            --cloud)
                INSTALL_TYPE="cloud"
                CLOUD_PROVIDER="$2"
                shift 2
                ;;
            --service)
                SETUP_SERVICE=true
                shift
                ;;
            --help)
                echo "使用方法: $0 [选项]"
                echo "选项:"
                echo "  --docker       使用Docker安装"
                echo "  --cloud PROVIDER  云环境安装 (aws/aliyun/tencent)"
                echo "  --service      配置系统服务"
                echo "  --help         显示帮助信息"
                exit 0
                ;;
            *)
                echo "未知参数: $1"
                exit 1
                ;;
        esac
    done
    
    # 执行安装
    case "$INSTALL_TYPE" in
        "docker")
            docker_install
            ;;
        "cloud")
            cloud_install
            ;;
        *)
            check_python
            install_dependencies
            check_nanobot
            install_sureclaw
            run_tests
            
            if [ "$SETUP_SERVICE" = true ]; then
                setup_systemd_service
            fi
            ;;
    esac
    
    echo ""
    echo "🎉 SureClaw安装完成！"
    echo "=================================================="
    echo "下一步："
    echo "1. 运行演示: python demo.py"
    echo "2. 查看帮助: sureclaw help"
    echo "3. 启动服务: python -m sureclaw"
    echo ""
    echo "文档："
    echo "- 安装指南: INSTALL_GUIDE.md"
    echo "- 使用说明: README.md"
    echo "- 技能文档: skills/README.md"
    echo "=================================================="
}

# 运行主函数
main "$@"