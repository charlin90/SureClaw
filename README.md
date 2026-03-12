[English](#sureclaw-english-version) | [中文](#sureclaw-chinese-version)

---

## <a name="sureclaw-english-version"></a> SureClaw (English Version)

# sureclaw

SureClaw - Lightweight, Reliable Office Automation Assistant with Enhanced Security

## 🎯 Core Features

- **🛡️ Enterprise-grade File Safety Checks** - Intelligent file type validation and naming convention checks.
- **⚙️ Business Process Validation** - Ensures logical correctness and compliance of office operations.
- **🔄 Intelligent Rollback & Recovery** - Quickly restore to a safe state upon operation failure.
- **📊 Complete Audit & Monitoring** - Real-time monitoring of operational behavior and performance metrics.
- **🔒 Includes Nanobot Source Code** - Full control, no reliance on upstream failures.

## 🚀 Quick Start

### Installation
```bash
pip install sureclaw
```

### Basic Usage
```python
from sureclaw import OfficeFileSafetyTool

# File safety check
tool = OfficeFileSafetyTool()
result = tool.execute({
    "files": ["report.pdf", "data.xlsx"],
    "operation": "merge",
    "context": "Monthly report merge"
})
print(result)
```

### Launch Interactive Mode
```bash
sureclaw
```

## 📖 Documentation

- [Installation Guide](docs/INSTALL_GUIDE.md)
- [Quick Start](docs/QUICK_START.md)
- [API Reference](docs/API.md)
- [Deployment Guide](docs/DEPLOYMENT.md)
- [Nanobot Source Management](docs/nanobot_source_info.json)

## 🔧 Development

### Setting up the Development Environment
```bash
git clone https://github.com/charlin90/SureClaw
cd sureclaw
pip install -e .[dev]
```

### Running Tests
```bash
pytest
```

### Code Formatting
```bash
black src/ tests/
isort src/ tests/
```

## 🔄 Syncing with Upstream Nanobot

### Automatic Sync
```bash
python scripts/sync_nanobot.py --sync
```

### Manual Management
```bash
# Backup the current version
python scripts/sync_nanobot.py --backup

# List backups
python scripts/sync_nanobot.py --list-backups

# Restore a backup
python scripts/sync_nanobot.py --restore <backup_name>
```

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 📞 Contact

- Project Homepage: https://github.com/charlin90/SureClaw
- Issue Tracker: https://github.com/charlin90/SureClaw/issues
- Author: charlin90 <413785909@qq.com>

## 🙏 Acknowledgements

This project is built upon [nanobot](https://github.com/ai16z/nanobot). Thanks to the original authors for their contributions.

---
<br>

## <a name="sureclaw-chinese-version"></a> SureClaw (中文版)

# sureclaw

SureClaw - 轻量、可靠且安全的办公自动化助手

## 🎯 核心特性

- **🛡️ 企业级文件安全检查** - 智能文件类型验证和命名规范检查
- **⚙️ 业务流程验证** - 确保办公操作逻辑正确性和合规性
- **🔄 智能回滚恢复** - 操作失败时快速恢复到安全状态
- **📊 完整审计监控** - 实时监控操作行为和性能指标
- **🔒 包含nanobot源码** - 完全控制，永不依赖失效

## 🚀 快速开始

### 安装
```bash
pip install sureclaw
```

### 基本使用
```python
from sureclaw import OfficeFileSafetyTool

# 文件安全检查
tool = OfficeFileSafetyTool()
result = tool.execute({
    "files": ["report.pdf", "data.xlsx"],
    "operation": "merge",
    "context": "月度报告合并"
})
print(result)
```

### 启动交互模式
```bash
sureclaw
```

## 📖 文档

- [安装指南](docs/INSTALL_GUIDE.md)
- [快速上手](docs/QUICK_START.md)
- [API文档](docs/API.md)
- [部署指南](docs/DEPLOYMENT.md)
- [nanobot源码管理](docs/nanobot_source_info.json)

## 🔧 开发

### 设置开发环境
```bash
git clone https://github.com/charlin90/SureClaw
cd sureclaw
pip install -e .[dev]
```

### 运行测试
```bash
pytest
```

### 代码格式化
```bash
black src/ tests/
isort src/ tests/
```

## 🔄 同步上游nanobot

### 自动同步
```bash
python scripts/sync_nanobot.py --sync
```

### 手动管理
```bash
# 备份当前版本
python scripts/sync_nanobot.py --backup

# 查看备份
python scripts/sync_nanobot.py --list-backups

# 恢复备份
python scripts/sync_nanobot.py --restore <backup_name>
```

## 📄 许可证

本项目采用 MIT 许可证 - 详见 [LICENSE](LICENSE) 文件。

## 📞 联系

- 项目主页: https://github.com/charlin90/SureClaw
- 问题反馈: https://github.com/charlin90/SureClaw/issues
- 作者: charlin90 <413785909@qq.com>

## 🙏 致谢

本项目基于 [nanobot](https://github.com/ai16z/nanobot) 构建，感谢原作者的贡献。
