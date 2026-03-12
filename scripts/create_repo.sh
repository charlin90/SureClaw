#!/bin/bash
# SureClaw独立仓库初始化脚本
# 自动化创建独立的Git仓库

set -e

# 颜色定义
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m'

print_header() {
    echo -e "${BLUE}==================================================${NC}"
    echo -e "${BLUE}🏢 SureClaw 独立仓库创建助手${NC}"
    echo -e "${BLUE}==================================================${NC}"
}

print_success() {
    echo -e "${GREEN}✅ $1${NC}"
}

print_warning() {
    echo -e "${YELLOW}⚠️  $1${NC}"
}

print_error() {
    echo -e "${RED}❌ $1${NC}"
}

print_info() {
    echo -e "${BLUE}ℹ️  $1${NC}"
}

# 检查环境
check_environment() {
    print_info "检查环境..."
    
    # 检查Git
    if ! command -v git &> /dev/null; then
        print_error "未安装Git，请先安装Git"
        exit 1
    fi
    
    # 检查Python
    if ! command -v python &> /dev/null && ! command -v python3 &> /dev/null; then
        print_error "未安装Python，请先安装Python 3.11+"
        exit 1
    fi
    
    print_success "环境检查通过"
}

# 获取项目信息
get_project_info() {
    print_info "收集项目信息..."
    
    # 项目名称
    read -p "项目名称 [sureclaw]: " PROJECT_NAME
    PROJECT_NAME=${PROJECT_NAME:-sureclaw}
    
    # 项目描述
    read -p "项目描述 [SureClaw - Lightweight, Reliable Office Automation Assistant]: " PROJECT_DESC
    PROJECT_DESC=${PROJECT_DESC:-"SureClaw - Lightweight, Reliable Office Automation Assistant"}
    
    # 作者信息
    read -p "作者姓名: " AUTHOR_NAME
    read -p "作者邮箱: " AUTHOR_EMAIL
    
    # 项目URL
    read -p "项目URL [https://github.com/your-username/$PROJECT_NAME]: " PROJECT_URL
    PROJECT_URL=${PROJECT_URL:-"https://github.com/your-username/$PROJECT_NAME"}
    
    # 许可证
    echo "选择许可证："
    echo "1. MIT (推荐)"
    echo "2. Apache 2.0"
    echo "3. GPL v3"
    read -p "选择 [1]: " LICENSE_CHOICE
    LICENSE_CHOICE=${LICENSE_CHOICE:-1}
    
    case $LICENSE_CHOICE in
        1) LICENSE="MIT" ;;
        2) LICENSE="Apache-2.0" ;;
        3) LICENSE="GPL-3.0" ;;
        *) LICENSE="MIT" ;;
    esac
    
    print_success "项目信息收集完成"
}

# 创建项目目录
create_project_directory() {
    print_info "创建项目目录..."
    
    if [ -d "$PROJECT_NAME" ]; then
        print_warning "目录 $PROJECT_NAME 已存在"
        read -p "是否继续？(y/N): " -n 1 -r
        echo
        if [[ ! $REPLY =~ ^[Yy]$ ]]; then
            exit 1
        fi
    else
        mkdir -p "$PROJECT_NAME"
    fi
    
    cd "$PROJECT_NAME"
    print_success "项目目录创建完成: $(pwd)"
}

# 初始化Git仓库
init_git_repo() {
    print_info "初始化Git仓库..."
    
    git init
    git config init.defaultBranch main
    
    # 配置用户信息（如果未设置）
    if [ -n "$AUTHOR_NAME" ]; then
        git config user.name "$AUTHOR_NAME"
    fi
    
    if [ -n "$AUTHOR_EMAIL" ]; then
        git config user.email "$AUTHOR_EMAIL"
    fi
    
    print_success "Git仓库初始化完成"
}

# 创建项目结构
create_project_structure() {
    print_info "创建项目结构..."
    
    # 主要目录
    mkdir -p src/sureclaw/{agent/tools/office,skills}
    mkdir -p tests
    mkdir -p docs
    mkdir -p examples
    mkdir -p scripts
    mkdir -p docker
    mkdir -p config
    mkdir -p .github/workflows
    
    print_success "项目结构创建完成"
}

# 复制SureClaw文件
copy_sureclaw_files() {
    print_info "复制SureClaw文件..."
    
    # 检查源目录
    local source_dir="../sureclaw"
    if [ ! -d "$source_dir" ]; then
        print_error "未找到SureClaw源目录: $source_dir"
        print_info "请确保从正确的目录运行此脚本"
        exit 1
    fi
    
    # 复制核心文件
    cp -r "$source_dir"/* src/sureclaw/ 2>/dev/null || true
    
    # 复制文档
    cp "$source_dir"/*.md docs/ 2>/dev/null || true
    cp "$source_dir"/install.sh scripts/ 2>/dev/null || true
    cp "$source_dir"/submit.sh scripts/ 2>/dev/null || true
    
    print_success "SureClaw文件复制完成"
}

# 创建项目配置文件
create_project_files() {
    print_info "创建项目配置文件..."
    
    # 创建pyproject.toml
    cat > pyproject.toml << EOF
[build-system]
requires = ["setuptools>=61.0", "wheel"]
build-backend = "setuptools.build_meta"

[project]
name = "$PROJECT_NAME"
version = "0.1.0"
description = "$PROJECT_DESC"
readme = "README.md"
requires-python = ">=3.11"
license = {text = "$LICENSE"}
authors = [
    {name = "$AUTHOR_NAME", email = "$AUTHOR_EMAIL"}
]
keywords = ["office", "automation", "ai", "assistant", "security", "nanobot"]
classifiers = [
    "Development Status :: 4 - Beta",
    "Intended Audience :: Developers",
    "Intended Audience :: End Users/Desktop",
    "License :: OSI Approved :: $LICENSE",
    "Programming Language :: Python :: 3",
    "Programming Language :: Python :: 3.11",
    "Programming Language :: Python :: 3.12",
    "Topic :: Office/Business",
    "Topic :: Software Development :: Libraries :: Python Modules",
    "Topic :: System :: Systems Administration",
    "Topic :: Security",
]

dependencies = [
    "nanobot-ai>=0.1.4",
    "pydantic>=2.0.0",
    "loguru>=0.7.0",
    "pyyaml>=6.0",
]

[project.optional-dependencies]
dev = [
    "pytest>=7.0.0",
    "pytest-asyncio>=0.21.0",
    "black>=23.0.0",
    "isort>=5.12.0",
    "mypy>=1.0.0",
]

[project.urls]
Homepage = "$PROJECT_URL"
Repository = "$PROJECT_URL"
"Bug Tracker" = "$PROJECT_URL/issues"

[project.scripts]
$PROJECT_NAME = "sureclaw.main:main"

[tool.setuptools.packages.find]
where = ["src"]

[tool.black]
line-length = 100
target-version = ['py311']

[tool.isort]
profile = "black"
multi_line_output = 3
line_length = 100
EOF

    # 创建README.md
    cat > README.md << EOF
# $PROJECT_NAME

$PROJECT_DESC

## 🎯 核心特性

- **🛡️ 文件安全检查** - 智能文件类型验证和命名规范检查
- **⚙️ 业务流程验证** - 确保办公操作逻辑正确性和合规性
- **🔄 智能回滚恢复** - 操作失败时快速恢复到安全状态
- **📊 完整审计监控** - 实时监控操作行为和性能指标

## 🚀 快速开始

### 安装
\`\`\`bash
pip install $PROJECT_NAME
\`\`\`

### 基本使用
\`\`\`python
from sureclaw.agent.tools.office import OfficeFileSafetyTool

# 文件安全检查
tool = OfficeFileSafetyTool()
result = tool.execute({
    "files": ["report.pdf", "data.xlsx"],
    "operation": "merge",
    "context": "月度报告合并"
})
print(result)
\`\`\`

## 📖 文档

- [安装指南](docs/INSTALL_GUIDE.md)
- [快速上手](docs/QUICK_START.md)
- [API文档](docs/API.md)
- [部署指南](docs/DEPLOYMENT.md)

## 🤝 贡献

欢迎贡献代码！请阅读我们的[贡献指南](CONTRIBUTING.md)。

## 📄 许可证

本项目采用 $LICENSE 许可证 - 详见 [LICENSE](LICENSE) 文件。

## 📞 联系

- 项目主页: $PROJECT_URL
- 问题反馈: $PROJECT_URL/issues
- 作者: $AUTHOR_NAME <$AUTHOR_EMAIL>
EOF

    # 创建.gitignore
    cat > .gitignore << EOF
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
*.egg-info/
.installed.cfg
*.egg
MANIFEST

# Virtual environments
venv/
env/
ENV/

# IDE
.vscode/
.idea/
*.swp
*.swo
*~

# Testing
.pytest_cache/
.coverage
htmlcov/

# SureClaw specific
.sureclaw/
workspace/
logs/
*.log

# OS
.DS_Store
Thumbs.db

# Temporary files
*.tmp
*.temp
.cache/
EOF

    # 创建LICENSE文件
    case $LICENSE in
        "MIT")
            cat > LICENSE << EOF
MIT License

Copyright (c) $(date +%Y) $AUTHOR_NAME

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
EOF
            ;;
        "Apache-2.0")
            cat > LICENSE << EOF
Apache License
Version 2.0, January 2004
http://www.apache.org/licenses/

Copyright $(date +%Y) $AUTHOR_NAME

Licensed under the Apache License, Version 2.0 (the "License");
you may not use this file except in compliance with the License.
You may obtain a copy of the License at

    http://www.apache.org/licenses/LICENSE-2.0

Unless required by applicable law or agreed to in writing, software
distributed under the License is distributed on an "AS IS" BASIS,
WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
See the License for the specific language governing permissions and
limitations under the License.
EOF
            ;;
    esac

    print_success "项目配置文件创建完成"
}

# 创建GitHub Actions工作流
create_github_actions() {
    print_info "创建GitHub Actions工作流..."
    
    mkdir -p .github/workflows
    
    cat > .github/workflows/ci.yml << 'EOF'
name: CI

on:
  push:
    branches: [ main, develop ]
  pull_request:
    branches: [ main ]

jobs:
  test:
    runs-on: ubuntu-latest
    strategy:
      matrix:
        python-version: [3.11, 3.12]

    steps:
    - uses: actions/checkout@v4
    
    - name: Set up Python ${{ matrix.python-version }}
      uses: actions/setup-python@v4
      with:
        python-version: ${{ matrix.python-version }}
    
    - name: Install dependencies
      run: |
        python -m pip install --upgrade pip
        pip install -e .[dev]
    
    - name: Lint with black and isort
      run: |
        black --check src/ tests/
        isort --check-only src/ tests/
    
    - name: Type check with mypy
      run: |
        mypy src/
    
    - name: Test with pytest
      run: |
        pytest
    
    - name: Upload coverage reports
      uses: codecov/codecov-action@v3
      with:
        file: ./coverage.xml
        flags: unittests
        name: codecov-umbrella

  security:
    runs-on: ubuntu-latest
    steps:
    - uses: actions/checkout@v4
    
    - name: Run security checks
      run: |
        pip install bandit safety
        bandit -r src/
        safety check
EOF

    print_success "GitHub Actions工作流创建完成"
}

# 验证项目
validate_project() {
    print_info "验证项目..."
    
    # 检查Python语法
    if ! python -m py_compile src/sureclaw/__init__.py 2>/dev/null; then
        print_error "Python语法检查失败"
        return 1
    fi
    
    # 检查导入
    if ! python -c "import sys; sys.path.insert(0, 'src'); import sureclaw; print('✅ 导入成功')" 2>/dev/null; then
        print_error "模块导入检查失败"
        return 1
    fi
    
    print_success "项目验证通过"
}

# 初始提交
initial_commit() {
    print_info "创建初始提交..."
    
    git add .
    
    git commit -m "Initial commit: SureClaw office automation security framework

🎯 SureClaw - Lightweight, Reliable Office Automation Assistant

**Core Security Tools:**
- 🛡️ office_file_safety_check: File type validation and naming convention checks
- ⚙️ office_workflow_validator: Business process logic verification
- 🔄 office_rollback: Intelligent checkpoint creation and recovery
- 📊 office_audit: Complete operation monitoring and reporting

**Key Features:**
- Zero-intrusive integration with nanobot framework
- Enterprise-grade security standards
- Production-ready with comprehensive documentation
- Modular design for flexible deployment

**Includes:**
- Complete office security toolset
- Comprehensive skill documentation
- Installation and deployment guides
- Docker and cloud deployment support
- Full test coverage and examples

Ready for enterprise office automation with professional security assurance."
    
    print_success "初始提交创建完成"
}

# 显示完成信息
show_completion_info() {
    echo ""
    echo -e "${GREEN}==================================================${NC}"
    echo -e "${GREEN}🎉 SureClaw独立仓库创建完成！${NC}"
    echo -e "${GREEN}==================================================${NC}"
    echo ""
    echo -e "${BLUE}📁 项目位置:${NC} $(pwd)"
    echo -e "${BLUE}📊 文件统计:${NC} $(find . -type f -not -path './.git/*' | wc -l) 个文件"
    echo -e "${BLUE}📝 提交信息:${NC} 初始提交已创建"
    echo ""
    echo -e "${YELLOW}下一步操作：${NC}"
    echo "  1. 推送到远程仓库："
    echo "     git remote add origin https://github.com/your-username/$PROJECT_NAME.git"
    echo "     git push -u origin main"
    echo ""
    echo "  2. 安装项目："
    echo "     pip install -e ."
    echo ""
    echo "  3. 运行测试："
    echo "     python -m sureclaw.demo"
    echo ""
    echo "  4. 查看文档："
    echo "     cat README.md"
    echo ""
    echo -e "${GREEN}项目已准备就绪，可以开始开发！${NC}"
}

# 主函数
main() {
    print_header
    
    # 执行各个步骤
    check_environment
    get_project_info
    create_project_directory
    init_git_repo
    create_project_structure
    copy_sureclaw_files
    create_project_files
    create_github_actions
    validate_project
    initial_commit
    show_completion_info
}

# 处理命令行参数
case "${1:-}" in
    --help|-h)
        echo "SureClaw独立仓库创建脚本"
        echo "使用方法: $0 [选项]"
        echo ""
        echo "选项:"
        echo "  --help, -h     显示帮助信息"
        echo "  --quick        快速模式（使用默认配置）"
        exit 0
        ;;
    --quick)
        print_header
        print_info "快速模式启动..."
        
        # 使用默认配置
        PROJECT_NAME="sureclaw"
        PROJECT_DESC="SureClaw - Lightweight, Reliable Office Automation Assistant"
        AUTHOR_NAME="$(git config user.name 2>/dev/null || echo "Developer")"
        AUTHOR_EMAIL="$(git config user.email 2>/dev/null || echo "dev@example.com")"
        PROJECT_URL="https://github.com/your-username/sureclaw"
        LICENSE="MIT"
        
        # 执行快速创建
        check_environment
        create_project_directory
        init_git_repo
        create_project_structure
        copy_sureclaw_files
        create_project_files
        validate_project
        initial_commit
        show_completion_info
        exit 0
        ;;
esac

# 运行主函数
main "$@"