---
name: office_file_safety_check
description: 办公文件安全检查 - 确保文件操作符合企业安全要求
metadata: {"nanobot":{"emoji":"🛡️","requires":{"tools":["office_file_safety_check"]},"category":"office_safety"}}
---

# 办公文件安全检查

在执行任何办公文件操作前，必须使用此工具进行安全检查，确保符合企业安全策略。

## 使用场景

### 📋 批量文件处理前
```python
office_file_safety_check({
    "files": ["report.pdf", "data.xlsx", "summary.docx"],
    "operation": "merge",
    "context": "月度报告整理"
})
```

### 🔄 文件整理操作
```python
office_file_safety_check({
    "files": ["*.pdf", "*.docx"],
    "operation": "organize", 
    "context": "项目文档归档"
})
```

### ⚠️ 删除操作前
```python
office_file_safety_check({
    "files": ["temp_*.tmp", "backup_old"],
    "operation": "delete",
    "context": "清理临时文件"
})
```

## 检查项目

### 🎯 文件类型验证
- ✅ **允许类型**：`.pdf`, `.docx`, `.xlsx`, `.pptx`, `.txt`, `.csv`
- ❌ **风险类型**：`.exe`, `.bat`, `.cmd`, `.msi`, `.dll`
- ⚠️ **特殊注意**：压缩包`.zip`, `.rar`需要额外确认

### 📝 命名规范检查
- ✅ **推荐命名**：`2024-01-15_报告_v1.2.pdf`
- ⚠️ **警告命名**：包含特殊字符、过长的文件名
- ❌ **拒绝命名**：系统保留名、路径遍历尝试

### 📊 批量操作安全
- **数量限制**：单次操作不超过1000个文件
- **大小检查**：总大小不超过10GB
- **重复检测**：自动识别重复文件
- **渐进建议**：大量文件建议分批处理

### 🔒 关键文件保护
自动识别并保护以下模式文件：
- `*备份*`, `*backup*`, `*重要*`, `*模板*`
- `*原始*`, `*original*`, `*归档*`, `*archive*`

## 最佳实践

### 🎯 操作前必检
```python
# ✅ 正确做法
result = await office_file_safety_check({...})
if "✅" in result:
    # 安全，继续操作
    pass
else:
    # 存在风险，停止操作
    return result
```

### 📋 上下文说明
```python
# ✅ 提供详细上下文
office_file_safety_check({
    "files": files,
    "operation": "merge",
    "context": "2024年Q1财务报告合并 - 包含资产负债表、利润表、现金流量表"
})
```

### ⚡ 智能处理建议
```python
# 根据检查结果调整策略
result = await office_file_safety_check({...})
if "批量警告" in result:
    # 建议分批处理
    batch_size = 100
    for i in range(0, len(files), batch_size):
        batch = files[i:i+batch_size]
        # 处理小批次
```

## 常见场景处理

### 📄 PDF合并场景
```python
office_file_safety_check({
    "files": ["chapter1.pdf", "chapter2.pdf", "chapter3.pdf"],
    "operation": "merge",
    "context": "技术文档合并 - 包含封面、目录、正文、附录"
})
```

### 📊 Excel数据处理
```python
office_file_safety_check({
    "files": ["sales_jan.xlsx", "sales_feb.xlsx", "sales_mar.xlsx"],
    "operation": "read",
    "context": "季度销售数据汇总分析"
})
```

### 📧 邮件附件处理
```python
office_file_safety_check({
    "files": ["attachment_*.pdf", "report_*.docx"],
    "operation": "organize",
    "context": "客户邮件附件整理归档"
})
```

## 错误处理

### ❌ 检查失败时
```python
result = await office_file_safety_check({...})
if result.startswith("Error:"):
    # 详细分析错误原因
    error_type = result.split(":")[1].strip()
    if "文件类型" in error_type:
        # 处理文件类型错误
        pass
    elif "命名规范" in error_type:
        # 处理命名错误
        pass
```

### ⚠️ 警告信息处理
```python
if "警告" in result:
    # 提取警告详情
    warnings = [line for line in result.split('\n') if '警告' in line]
    # 根据警告调整操作参数
```

## 💡 专业提示

1. **预防胜于治疗**：所有文件操作前都必须检查
2. **详细上下文**：提供越详细的上下文，检查结果越准确
3. **分批处理**：大量文件操作时，主动分批处理
4. **备份重要文件**：对识别出的重要文件，先创建备份
5. **定期审查**：定期检查安全策略的有效性

记住：**安全永远是第一位的！** 🛡️