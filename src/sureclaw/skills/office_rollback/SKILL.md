---
name: office_rollback
description: 办公操作回滚 - 智能状态恢复和错误处理
metadata: {"nanobot":{"emoji":"🔄","requires":{"tools":["office_rollback"]},"category":"office_safety"}}
---

# 办公操作回滚

提供智能的操作回滚和状态恢复功能，确保办公操作的安全性和可恢复性。在操作失败时能够快速恢复到原始状态。

## 使用场景

### 🎯 操作前创建检查点
```python
# 在执行重要操作前创建检查点
office_rollback({
    "action": "create_checkpoint",
    "operation_id": "quarterly_report_merge_2024Q1",
    "operation_type": "pdf_merge",
    "files": [
        "financial_report_Q1.pdf",
        "sales_report_Q1.pdf", 
        "operations_report_Q1.pdf",
        "appendix_compliance.pdf"
    ],
    "parameters": {
        "output_name": "2024-Q1-综合报告-v1.0.pdf",
        "merge_order": "financial,sales,operations,appendix",
        "bookmark_generation": True,
        "compression_level": "standard"
    }
})
```

### ❌ 操作失败时回滚
```python
# 当操作失败时执行回滚
office_rollback({
    "action": "rollback",
    "operation_id": "quarterly_report_merge_2024Q1",
    "failed_step": "PDF合并过程中出现格式错误 - 文件financial_report_Q1.pdf包含不兼容的字体",
    "partial_completion": True,
    "affected_files": ["temp_merged_001.pdf", "temp_merged_002.pdf"]
})
```

### 📋 查看可用检查点
```python
# 列出所有可用的检查点
office_rollback({
    "action": "list_checkpoints",
    "filter_by_type": "pdf_merge",
    "max_age_days": 7,
    "include_metadata": True
})
```

### 🧹 清理过期检查点
```python
# 定期清理过期的检查点
office_rollback({
    "action": "cleanup",
    "max_age_days": 30,
    "operation_type": "pdf_merge",
    "dry_run": True  # 先预览要删除的检查点
})
```

## 核心功能

### 🎯 智能检查点创建
- **文件状态快照**：记录操作前的完整文件状态
- **元数据保存**：保存操作参数、时间戳、用户信息
- **增量备份**：只备份变更的文件，节省存储空间
- **压缩存储**：使用高效压缩算法减少存储占用

### 🔄 精确回滚恢复
- **选择性回滚**：可以回滚到任意检查点状态
- **部分恢复**：支持只恢复特定的文件或目录
- **冲突解决**：智能处理回滚过程中的文件冲突
- **验证机制**：回滚后自动验证文件完整性

### 📊 检查点管理
- **生命周期管理**：自动管理检查点的创建、使用和过期
- **元数据查询**：支持按多种条件搜索和筛选检查点
- **存储优化**：自动清理过期和无用的检查点
- **空间监控**：监控回滚存储空间的使用情况

### ⚡ 性能优化
- **异步操作**：检查点创建和回滚都是异步执行
- **增量处理**：只处理变更的部分，提高性能
- **缓存机制**：智能缓存常用数据，加速回滚过程
- **并发控制**：支持多个回滚操作的并发执行

## 最佳实践

### 🎯 渐进式操作策略
```python
# 1. 先创建检查点
checkpoint = await office_rollback({
    "action": "create_checkpoint",
    "operation_id": "batch_process_test",
    "operation_type": "file_organization",
    "files": sample_files[:10]  # 先用小批量测试
})

# 2. 执行小批量测试
# ... 执行具体操作 ...

# 3. 如果测试成功，再进行全量操作
if test_success:
    full_checkpoint = await office_rollback({
        "action": "create_checkpoint", 
        "operation_id": "batch_process_full",
        "files": all_files
    })
```

### 📋 详细的失败信息
```python
# ✅ 提供详细的失败信息
rollback_result = await office_rollback({
    "action": "rollback",
    "operation_id": "email_campaign_2024_001",
    "failed_step": "邮件发送阶段失败 - SMTP服务器连接超时(30秒)，错误码: 421 Service not available",
    "error_details": {
        "error_code": "SMTP_421",
        "failed_recipients": ["client1@company.com", "client2@company.com"],
        "success_count": 45,
        "failure_count": 5,
        "error_timestamp": "2024-01-15T09:30:15Z"
    },
    "recovery_suggestion": "检查网络连接，稍后重试或更换SMTP服务器"
})
```

### 🔍 回滚前分析
```python
# 先分析回滚影响
analysis = await office_rollback({
    "action": "analyze_rollback",
    "operation_id": "data_migration_2024",
    "target_checkpoint": "checkpoint_2024_01_14_143000",
    "current_state": {
        "modified_files": 150,
        "new_files": 25,
        "deleted_files": 10
    }
})

# 根据分析结果决定是否回滚
if "安全" in analysis:
    rollback_result = await office_rollback({
        "action": "rollback",
        "operation_id": "data_migration_2024"
    })
```

## 特定场景指南

### 📄 文档处理回滚
```python
# 复杂的文档处理流程
doc_processing_checkpoint = await office_rollback({
    "action": "create_checkpoint",
    "operation_id": "quarterly_docs_processing",
    "operation_type": "document_conversion",
    "files": [
        "financial_report.docx",
        "operations_summary.docx", 
        "market_analysis.docx",
        "compliance_report.docx"
    ],
    "parameters": {
        "conversion_chain": ["docx_to_pdf", "pdf_merge", "add_watermark", "encrypt"],
        "output_format": "pdf",
        "quality_settings": "high",
        "security_level": "confidential"
    },
    "backup_strategy": "full_backup"  # 重要文档使用完整备份
})

# 如果转换过程中出现问题
if conversion_failed:
    rollback_result = await office_rollback({
        "action": "rollback",
        "operation_id": "quarterly_docs_processing",
        "failed_step": "PDF合并后发现页面方向不一致，部分页面为横向，部分为纵向",
        "partial_rollback": True,  # 只回滚出问题的部分
        "affected_range": "market_analysis.docx"
    })
```

### 📊 数据处理回滚
```python
# 大规模数据迁移
data_migration_checkpoint = await office_rollback({
    "action": "create_checkpoint",
    "operation_id": "customer_data_migration",
    "operation_type": "data_transformation",
    "files": [
        "customer_database_backup.sql",
        "transformation_scripts/",
        "validation_rules.json",
        "rollback_procedures.sql"
    ],
    "parameters": {
        "source_system": "legacy_crm",
        "target_system": "new_crm",
        "transformation_steps": 5,
        "validation_checks": 12,
        "estimated_duration": "2_hours"
    },
    "monitoring_enabled": True,
    "progress_tracking": True
})
```

### 📧 邮件系统回滚
```python
# 邮件营销活动的回滚
email_campaign_checkpoint = await office_rollback({
    "action": "create_checkpoint",
    "operation_id": "product_launch_email_campaign",
    "operation_type": "email_automation",
    "files": [
        "email_templates/product_launch.html",
        "recipient_lists/customers.csv",
        "campaign_settings.json",
        "tracking_config.json"
    ],
    "parameters": {
        "recipient_count": 5000,
        "campaign_type": "product_announcement",
        "personalization_level": "high",
        "tracking_enabled": True,
        "schedule": "immediate"
    },
    "rollback_strategy": "gradual"  # 逐步回滚，减少影响
})
```

## 错误处理

### ❌ 回滚失败处理
```python
try:
    rollback_result = await office_rollback({
        "action": "rollback",
        "operation_id": "failed_operation"
    })
    
    if rollback_result.startswith("Error:"):
        error_type = rollback_result.split(":")[1].strip()
        
        if "检查点不存在" in error_type:
            # 创建新的检查点或寻找替代方案
            pass
        elif "文件冲突" in error_type:
            # 手动解决冲突或使用强制回滚
            pass
        elif "权限不足" in error_type:
            # 提升权限或联系管理员
            pass
        
except Exception as e:
    # 记录错误并寻求人工干预
    logger.error(f"回滚操作失败: {e}")
    # 发送告警通知管理员
```

### ⚠️ 部分回滚处理
```python
# 当只有部分文件需要回滚时
partial_rollback_result = await office_rollback({
    "action": "rollback",
    "operation_id": "complex_batch_operation",
    "rollback_scope": {
        "files_only": ["problematic_file_1.pdf", "problematic_file_2.xlsx"],
        "exclude_patterns": ["*_success.pdf", "*_completed.xlsx"],
        "preserve_new_files": True,  # 保留新创建的成功文件
        "preserve_modifications": False  # 回滚有问题的修改
    },
    "conflict_resolution": "manual_review"  # 冲突时人工审查
})
```

## 高级功能

### 📈 回滚影响分析
```python
# 分析回滚的潜在影响
impact_analysis = await office_rollback({
    "action": "analyze_impact",
    "operation_id": "critical_system_update",
    "rollback_target": "checkpoint_pre_update",
    "current_dependencies": {
        "integrated_systems": ["crm", "erp", "reporting"],
        "user_sessions": 150,
        "scheduled_tasks": ["backup", "sync", "report"]
    },
    "business_continuity": {
        "maximum_downtime": "30_minutes",
        "critical_functions": ["order_processing", "payment_system"],
        "user_notification": True
    }
})
```

### 🔄 多级回滚策略
```python
# 设置多级回滚检查点
checkpoint_chain = []

# 级别1: 操作前检查点
level1 = await office_rollback({
    "action": "create_checkpoint",
    "operation_id": "data_migration_level1",
    "checkpoint_level": 1,
    "description": "操作前基础状态"
})
checkpoint_chain.append(level1)

# 级别2: 关键步骤检查点
level2 = await office_rollback({
    "action": "create_checkpoint", 
    "operation_id": "data_migration_level2",
    "checkpoint_level": 2,
    "description": "数据验证完成状态"
})
checkpoint_chain.append(level2)

# 需要时可以选择性回滚到任意级别
```

## 💡 专业建议

1. **预防性检查点**：重要操作前必须创建检查点
2. **详细记录**：记录完整的操作上下文和参数
3. **定期清理**：定期清理过期的检查点，节省存储
4. **测试回滚**：定期测试回滚功能，确保可用性
5. **监控告警**：建立回滚操作的监控和告警机制
6. **文档记录**：记录所有回滚操作的原因和结果
7. **权限控制**：严格控制回滚操作的执行权限
8. **备份策略**：结合外部备份，提供多重保障

记住：**有备无患，回滚是最后的保障！** 🔄