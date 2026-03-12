# SureClaw安装和使用指南 - 完整版

## 🚀 安装方式

### 方式1: 本地直接运行（推荐）

#### 前提条件
- Python 3.11+ 已安装
- nanobot已安装并配置
- Git（可选，用于更新）

#### 快速安装步骤
```bash
# 1. 进入nanobot项目目录
cd /path/to/nanobot-main/nanobot-main

# 2. 验证nanobot是否正常工作
python -m nanobot --help

# 3. 进入SureClaw目录
cd sureclaw

# 4. 运行安装验证
python -c "from sureclaw.agent.tools.office import OfficeFileSafetyTool; print('✅ SureClaw安装成功')"

# 5. 运行演示
python demo.py
```

#### 启动SureClaw
```bash
# 方法A: 直接启动
python __main__.py

# 方法B: 作为模块启动
python -m sureclaw

# 方法C: 集成到nanobot启动
python -m nanobot agent --workspace ./workspace --provider openrouter
# 然后在对话中使用SureClaw工具
```

### 方式2: 作为Python包安装

#### 安装步骤
```bash
# 1. 安装SureClaw包
cd sureclaw
pip install -e .

# 2. 验证安装
sureclaw --help

# 3. 测试工具
python -c "import sureclaw; print('✅ SureClaw包安装成功')"
```

#### 使用方式
```bash
# 使用SureClaw命令
sureclaw help
sureclaw office_tools
sureclaw examples

# 在Python中使用
from sureclaw.integration import create_sureclaw_loop
from sureclaw.agent.tools.office import OfficeFileSafetyTool
```

### 方式3: Docker容器化安装（推荐生产环境）

#### 创建Dockerfile
```dockerfile
# Dockerfile.sureclaw
FROM python:3.11-slim

# 安装系统依赖
RUN apt-get update && apt-get install -y \
    git \
    curl \
    && rm -rf /var/lib/apt/lists/*

# 设置工作目录
WORKDIR /app

# 复制nanobot项目（假设与SureClaw在同一目录）
COPY . /app/

# 安装Python依赖
RUN pip install --no-cache-dir -r requirements.txt
RUN pip install -e ./sureclaw

# 创建非root用户
RUN useradd -m -u 1000 sureclaw && chown -R sureclaw:sureclaw /app
USER sureclaw

# 暴露端口（如果需要Web界面）
EXPOSE 8000

# 启动命令
CMD ["python", "-m", "sureclaw"]
```

#### Docker安装步骤
```bash
# 1. 构建镜像
docker build -f Dockerfile.sureclaw -t sureclaw:latest .

# 2. 运行容器
docker run -d \
  --name sureclaw \
  -v $(pwd)/workspace:/app/workspace \
  -v $(pwd)/config:/app/config \
  sureclaw:latest

# 3. 验证运行
docker logs sureclaw
docker exec sureclaw sureclaw help
```

### 方式4: 云原生安装方案

#### AWS ECS部署
```yaml
# docker-compose.yml
version: '3.8'
services:
  sureclaw:
    build:
      context: .
      dockerfile: Dockerfile.sureclaw
    environment:
      - AWS_REGION=us-west-2
      - NANOBOT_PROVIDER=openrouter
      - NANOBOT_WORKSPACE=/app/workspace
    volumes:
      - ./workspace:/app/workspace
      - ./config:/app/config
    ports:
      - "8000:8000"
    restart: unless-stopped
    
  redis:
    image: redis:7-alpine
    ports:
      - "6379:6379"
      
  postgres:
    image: postgres:15
    environment:
      POSTGRES_DB: sureclaw
      POSTGRES_USER: sureclaw
      POSTGRES_PASSWORD: your_password
    volumes:
      - postgres_data:/var/lib/postgresql/data

volumes:
  postgres_data:
```

#### Kubernetes部署
```yaml
# k8s-deployment.yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: sureclaw
spec:
  replicas: 3
  selector:
    matchLabels:
      app: sureclaw
  template:
    metadata:
      labels:
        app: sureclaw
    spec:
      containers:
      - name: sureclaw
        image: sureclaw:latest
        ports:
        - containerPort: 8000
        env:
        - name: NANOBOT_PROVIDER
          value: "openrouter"
        - name: NANOBOT_WORKSPACE
          value: "/app/workspace"
        volumeMounts:
        - name: workspace
          mountPath: /app/workspace
        - name: config
          mountPath: /app/config
      volumes:
      - name: workspace
        persistentVolumeClaim:
          claimName: sureclaw-workspace
      - name: config
        configMap:
          name: sureclaw-config
---
apiVersion: v1
kind: Service
metadata:
  name: sureclaw-service
spec:
  selector:
    app: sureclaw
  ports:
  - protocol: TCP
    port: 80
    targetPort: 8000
  type: LoadBalancer
```

## ☁️ 云上安装方案

### 阿里云ECS部署
```bash
# 1. 创建ECS实例（推荐配置）
# - 实例类型: ecs.c6.large (2核4G)
# - 操作系统: Ubuntu 20.04 LTS
# - 存储: 100GB SSD
# - 带宽: 5Mbps

# 2. 连接服务器
ssh root@your-ecs-ip

# 3. 安装依赖
apt update && apt upgrade -y
apt install -y python3.11 python3-pip git curl

# 4. 安装SureClaw
git clone https://github.com/your-repo/nanobot-main.git
cd nanobot-main/nanobot-main/sureclaw
pip3 install -e .

# 5. 配置系统服务
cat > /etc/systemd/system/sureclaw.service << EOF
[Unit]
Description=SureClaw Office Automation Assistant
After=network.target

[Service]
Type=simple
User=sureclaw
WorkingDirectory=/opt/sureclaw
ExecStart=/usr/bin/python3 -m sureclaw
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
EOF

# 6. 启动服务
systemctl enable sureclaw
systemctl start sureclaw
systemctl status sureclaw
```

### 腾讯云CVM部署
```bash
# 1. 创建CVM实例
# - 实例规格: S3.MEDIUM4 (2核4G)
# - 操作系统: CentOS 8.0
# - 系统盘: 100GB 高性能云硬盘

# 2. 安装Docker（推荐）
curl -fsSL https://get.docker.com | bash
systemctl start docker
systemctl enable docker

# 3. 运行SureClaw容器
docker run -d \
  --name sureclaw \
  --restart always \
  -v /data/sureclaw/workspace:/app/workspace \
  -v /data/sureclaw/config:/app/config \
  -p 80:8000 \
  sureclaw/tencent-cloud:latest
```

### AWS EC2部署
```bash
# 1. 启动EC2实例
# - 实例类型: t3.medium (2核4G)
# - AMI: Amazon Linux 2
# - 存储: 100GB gp3
# - 安全组: 开放8000端口

# 2. 使用用户数据脚本
#!/bin/bash
yum update -y
yum install -y python3 git docker

# 安装SureClaw
git clone https://github.com/your-repo/nanobot-main.git
cd nanobot-main/nanobot-main/sureclaw
pip3 install -e .

# 启动服务
nohup python3 -m sureclaw > /var/log/sureclaw.log 2>&1 &
```

## 🎯 快速上手指南

### 第一步：验证安装
```bash
# 1. 检查基础功能
python -c "from sureclaw import __version__; print(f'SureClaw版本: {__version__}')"

# 2. 测试工具导入
python -c "from sureclaw.agent.tools.office import *; print('✅ 所有工具导入成功')"

# 3. 运行快速测试
python test_tools.py
```

### 第二步：基础使用
```python
# 在nanobot对话中使用
# 用户：帮我合并这些PDF文件
# AI：我先进行安全检查...

office_file_safety_check({
    "files": ["report1.pdf", "report2.pdf", "report3.pdf"],
    "operation": "merge",
    "context": "月度报告合并"
})

# 检查结果后继续操作...
```

### 第三步：高级功能
```python
# 完整的办公自动化流程

# 1. 安全检查
safety_check = office_file_safety_check({...})

# 2. 流程验证  
workflow_check = office_workflow_validator({...})

# 3. 创建检查点
checkpoint = office_rollback({...})

# 4. 执行具体操作
# ... 执行实际的文件操作 ...

# 5. 记录审计日志
audit_log = office_audit({...})
```

## 🔧 配置优化

### 生产环境配置
```yaml
# sureclaw_config.yaml
sureclaw:
  security:
    max_file_size: "1GB"
    max_batch_size: 1000
    allowed_extensions: [".pdf", ".docx", ".xlsx", ".pptx"]
    
  performance:
    async_workers: 4
    cache_size: "1GB"
    cleanup_interval: "24h"
    
  audit:
    retention_days: 365
    log_level: "INFO"
    export_format: "json"
    
  rollback:
    max_checkpoints: 50
    checkpoint_expiry: "7d"
    backup_location: "/backup/sureclaw/"
```

### 环境变量配置
```bash
# 基础配置
export SURECLAW_WORKSPACE=/data/sureclaw/workspace
export SURECLAW_LOG_LEVEL=INFO
export SURECLAW_MAX_FILE_SIZE=1GB

# 安全设置
export SURECLAW_SECURITY_MODE=strict
export SURECLAW_AUDIT_RETENTION=365d

# 性能调优
export SURECLAW_ASYNC_WORKERS=8
export SURECLAW_CACHE_SIZE=2GB
```

## 📊 监控和维护

### 健康检查
```bash
# 系统健康检查
curl -f http://localhost:8000/health || echo "❌ 服务异常"

# 日志检查
tail -f /var/log/sureclaw.log | grep ERROR

# 资源使用检查
docker stats sureclaw
```

### 备份策略
```bash
# 自动备份脚本
#!/bin/bash
BACKUP_DIR="/backup/sureclaw/$(date +%Y%m%d)"
mkdir -p $BACKUP_DIR

# 备份工作空间
cp -r /data/sureclaw/workspace $BACKUP_DIR/

# 备份配置
cp -r /data/sureclaw/config $BACKUP_DIR/

# 备份审计日志
cp -r /data/sureclaw/audit $BACKUP_DIR/

# 压缩备份
tar -czf $BACKUP_DIR.tar.gz $BACKUP_DIR
rm -rf $BACKUP_DIR

# 清理旧备份（保留30天）
find /backup/sureclaw -name "*.tar.gz" -mtime +30 -delete
```

## 🆘 故障排除

### 常见问题

1. **导入错误**
```bash
# 错误：ModuleNotFoundError: No module named 'sureclaw'
# 解决：
export PYTHONPATH=/path/to/nanobot-main/nanobot-main:$PYTHONPATH
```

2. **权限错误**
```bash
# 错误：Permission denied
# 解决：
chmod +x sureclaw/*.py
chown -R $USER:$USER sureclaw/
```

3. **依赖错误**
```bash
# 错误：ImportError: No module named 'nanobot'
# 解决：
pip install -e ../  # 安装nanobot
```

4. **路径错误**
```bash
# 错误：FileNotFoundError
# 解决：
cd /path/to/nanobot-main/nanobot-main/sureclaw
python __main__.py
```

### 获取帮助
```bash
# 查看帮助信息
sureclaw help
sureclaw office_tools
sureclaw examples

# 查看日志
tail -f /var/log/sureclaw.log

# 联系支持
# 在GitHub上提交issue或查看文档
```

## 🎉 开始使用

安装完成后，您就可以享受SureClaw带来的专业办公自动化安全保障了！

**建议的第一步**：
1. 运行演示脚本了解功能
2. 在测试环境中试用
3. 逐步应用到生产环境
4. 根据反馈持续优化

**记住**：安全永远是第一位的！🛡️