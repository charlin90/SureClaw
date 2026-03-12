# SureClaw - 快速上手指南

## 🚀 5分钟快速上手

### 第一步：安装（1分钟）
```bash
# 下载并运行安装脚本
cd /path/to/nanobot-main/nanobot-main/sureclaw
chmod +x install.sh
./install.sh

# 验证安装
python -c "from sureclaw import __version__; print('✅ 安装成功')"
```

### 第二步：运行演示（2分钟）
```bash
# 运行功能演示
python demo.py

# 查看工具列表
python cli.py office_tools
```

### 第三步：实际使用（2分钟）
```bash
# 启动SureClaw
python __main__.py

# 在对话中使用
用户：帮我合并这些PDF文件
AI：我先进行安全检查...
```

## 📋 常用操作速查

### 🛡️ 文件安全检查
```python
# 检查PDF文件是否可以安全合并
office_file_safety_check({
    "files": ["report1.pdf", "report2.pdf"],
    "operation": "merge",
    "context": "月度报告合并"
})
```

### ⚙️ 业务流程验证
```python
# 验证PDF合并流程
office_workflow_validator({
    "workflow_type": "pdf_merge",
    "parameters": {"files": ["*.pdf"], "output_name": "merged.pdf"}
})
```

### 🔄 创建检查点
```python
# 操作前创建检查点
office_rollback({
    "action": "create_checkpoint",
    "operation_id": "my_operation_001",
    "files": ["file1.pdf", "file2.pdf"]
})
```

### 📊 查看操作摘要
```python
# 获取今日操作摘要
office_audit({
    "action": "get_daily_report",
    "date": "2024-01-15"
})
```

## 🎯 典型使用场景

### 场景1：月度报告合并
```python
# 1. 安全检查
safety = office_file_safety_check({
    "files": ["jan_report.pdf", "feb_report.pdf", "mar_report.pdf"],
    "operation": "merge",
    "context": "Q1季度报告合并"
})

# 2. 流程验证
workflow = office_workflow_validator({
    "workflow_type": "pdf_merge",
    "parameters": {
        "files": ["jan_report.pdf", "feb_report.pdf", "mar_report.pdf"],
        "output_name": "2024-Q1-季度报告.pdf"
    }
})

# 3. 创建检查点
checkpoint = office_rollback({
    "action": "create_checkpoint",
    "operation_id": "q1_report_merge",
    "files": ["jan_report.pdf", "feb_report.pdf", "mar_report.pdf"]
})

# 4. 执行合并操作（使用其他工具）
# ... 实际合并操作 ...

# 5. 记录审计日志
audit = office_audit({
    "action": "log_operation",
    "operation_data": {
        "operation_id": "q1_report_merge",
        "operation_type": "pdf_merge",
        "success": True,
        "files_affected": 3
    }
})
```

### 场景2：文件批量重命名
```python
# 1. 安全检查
safety = office_file_safety_check({
    "files": ["doc1.pdf", "doc2.pdf", "doc3.pdf"],
    "operation": "rename",
    "context": "标准化文件命名"
})

# 2. 创建检查点
checkpoint = office_rollback({
    "action": "create_checkpoint",
    "operation_id": "batch_rename_001",
    "files": ["doc1.pdf", "doc2.pdf", "doc3.pdf"]
})

# 3. 执行重命名（如果安全检查通过）
# ... 执行重命名操作 ...
```

### 场景3：邮件附件处理
```python
# 1. 验证邮件自动化流程
workflow = office_workflow_validator({
    "workflow_type": "email_automation",
    "parameters": {
        "email_count": 50,
        "attachment_paths": ["/reports/daily/*.pdf"],
        "recipient_groups": ["team", "manager"]
    },
    "context": "每日报告自动分发"
})

# 2. 安全检查
safety = office_file_safety_check({
    "files": ["report1.pdf", "report2.pdf"],
    "operation": "read",
    "context": "邮件附件处理"
})

# 3. 记录操作日志
audit = office_audit({
    "action": "log_operation",
    "operation_data": {
        "operation_type": "email_automation",
        "recipient_count": 50,
        "success": True
    }
})
```

## ⚡ 快捷命令

### 常用CLI命令
```bash
# 查看帮助
sureclaw help

# 查看工具列表
sureclaw office_tools

# 查看使用示例
sureclaw examples

# 查看系统状态
sureclaw status
```

### 快速测试
```bash
# 测试所有工具
python test_tools.py

# 运行演示
python demo.py

# 验证安装
python -c "from sureclaw.agent.tools.office import *; print('✅ 就绪')"
```

## 🆘 常见问题快速解决

### Q1: 导入错误
```bash
# 错误：ImportError: No module named 'sureclaw'
# 解决：
cd /path/to/nanobot-main/nanobot-main
export PYTHONPATH=$(pwd):$PYTHONPATH
cd sureclaw
```

### Q2: 工具执行失败
```python
# 错误：Error: 文件类型检查失败
# 解决：检查文件扩展名是否在允许列表中
office_file_safety_check({
    "files": ["safe_file.pdf"],  # 使用安全文件类型
    "operation": "read"
})
```

### Q3: 权限错误
```bash
# 错误：Permission denied
# 解决：
chmod +x install.sh
chmod +x *.py
```

### Q4: 路径错误
```python
# 错误：找不到文件
# 解决：使用绝对路径或确保在工作目录中
office_file_safety_check({
    "files": ["/full/path/to/file.pdf"],  # 使用绝对路径
    "operation": "read"
})
```

## 📈 进阶使用

### 批量处理
```python
# 处理大量文件时采用分批策略
files = [f"file_{i}.pdf" for i in range(1, 101)]

# 每批处理20个文件
batch_size = 20
for i in range(0, len(files), batch_size):
    batch = files[i:i+batch_size]
    
    # 安全检查
    safety = office_file_safety_check({
        "files": batch,
        "operation": "process",
        "context": f"批量处理第{i//batch_size + 1}批"
    })
    
    if "✅" in safety:
        # 处理这批文件
        process_batch(batch)
```

### 自动化脚本
```python
#!/usr/bin/env python3
# daily_office_tasks.py

import asyncio
from sureclaw.agent.tools.office import *

async def daily_document_processing():
    """每日文档处理自动化"""
    
    # 1. 安全检查
    files = ["daily_report.pdf", "summary.xlsx"]
    safety = await office_file_safety_check({
        "files": files,
        "operation": "process",
        "context": "日常文档处理"
    })
    
    if "✅" not in safety:
        print(f"安全检查失败: {safety}")
        return
    
    # 2. 创建检查点
    checkpoint = await office_rollback({
        "action": "create_checkpoint",
        "operation_id": "daily_process",
        "files": files
    })
    
    # 3. 执行处理
    try:
        # ... 实际处理逻辑 ...
        print("✅ 处理完成")
        
        # 4. 记录审计
        await office_audit({
            "action": "log_operation",
            "operation_data": {
                "operation_id": "daily_process",
                "success": True
            }
        })
        
    except Exception as e:
        # 失败时回滚
        await office_rollback({
            "action": "rollback",
            "operation_id": "daily_process",
            "failed_step": str(e)
        })

if __name__ == "__main__":
    asyncio.run(daily_document_processing())
```

## 🎯 最佳实践总结

1. **安全第一**：所有操作前都要进行安全检查
2. **检查点必备**：重要操作前创建检查点
3. **分批处理**：大量文件要分批处理
4. **详细记录**：记录完整的操作上下文
5. **异常处理**：完善的错误处理机制
6. **定期审计**：定期查看操作审计报告
7. **持续优化**：根据监控数据优化流程

**记住：安全永远是第一位的！** 🛡️

## 📞 获取帮助

- **查看帮助**：`sureclaw help`
- **查看示例**：`sureclaw examples`
- **查看文档**：`cat README.md`
- **运行演示**：`python demo.py`

享受SureClaw带来的安全、可靠的办公自动化体验！🎉