---
name: office_workflow_validator
description: 办公业务流程验证 - 确保业务逻辑正确性和合规性
metadata: {"nanobot":{"emoji":"⚙️","requires":{"tools":["office_workflow_validator"]},"category":"office_safety"}}
---

# 办公业务流程验证

验证办公业务流程的逻辑正确性、数据完整性和合规性，确保操作符合企业标准。

## 使用场景

### 📄 PDF合并流程验证
```python
office_workflow_validator({
    "workflow_type": "pdf_merge",
    "parameters": {
        "files": ["chapter1.pdf", "chapter2.pdf", "chapter3.pdf"],
        "output_name": "2024-01-15_技术文档_v1.2.pdf",
        "page_range": "1-50",
        "orientation": "portrait"
    },
    "context": "产品技术文档合并 - 包含封面、目录、功能说明、API文档"
})
```

### 📁 文件整理流程验证
```python
office_workflow_validator({
    "workflow_type": "file_organization",
    "parameters": {
        "source_pattern": "*report*.pdf",
        "target_structure": "year/month/type",
        "naming_convention": "YYYY-MM-DD_description_vN.ext",
        "conflict_resolution": "version_suffix"
    },
    "context": "季度财务报告归档整理"
})
```

### 📧 邮件自动化验证
```python
office_workflow_validator({
    "workflow_type": "email_automation",
    "parameters": {
        "email_count": 150,
        "attachment_paths": ["/reports/daily/*.pdf"],
        "recipient_groups": ["manager", "team", "client"],
        "schedule": "daily_09:00",
        "template_file": "daily_report_template.html"
    },
    "context": "每日报告自动分发系统"
})
```

### 📊 报告生成流程验证
```python
office_workflow_validator({
    "workflow_type": "report_generation",
    "parameters": {
        "data_sources": ["sales_db", "inventory_db", "crm_api"],
        "output_formats": ["pdf", "excel", "powerpoint"],
        "template_version": "v2.1",
        "distribution_list": ["executives", "managers", "analysts"],
        "generation_schedule": "weekly_monday_08:00"
    },
    "context": "周度业务综合报告自动生成"
})
```

## 验证维度

### 🎯 业务逻辑验证
- **流程完整性**：检查必要的步骤是否齐全
- **数据一致性**：验证输入输出数据的逻辑关系
- **状态转换**：确保状态变更符合业务规则
- **异常处理**：验证错误情况和恢复机制

### 📋 数据质量验证
- **数据源有效性**：检查数据源是否存在且可访问
- **格式兼容性**：验证文件格式是否符合要求
- **命名规范性**：检查命名是否符合企业标准
- **版本一致性**：确保版本信息正确且一致

### ⚖️ 合规性验证
- **权限检查**：验证操作权限是否足够
- **数量限制**：检查批量操作的数量限制
- **频率控制**：验证操作频率是否合理
- **审计要求**：确保满足审计追踪要求

### 🔍 风险评估
- **操作风险**：评估操作失败的影响程度
- **数据风险**：检查数据丢失或损坏的风险
- **性能风险**：评估大规模操作的性能影响
- **安全风险**：识别潜在的安全漏洞

## 最佳实践

### 🎯 分阶段验证
```python
# ✅ 先验证小规模测试
small_test = office_workflow_validator({
    "workflow_type": "pdf_merge",
    "parameters": {"files": ["test1.pdf", "test2.pdf"]},
    "context": "小规模测试"
})

if "✅" in small_test:
    # 测试通过，再进行全量验证
    full_validation = office_workflow_validator({
        "workflow_type": "pdf_merge", 
        "parameters": {"files": all_files},
        "context": "正式生产环境"
    })
```

### 📊 详细参数说明
```python
# ✅ 提供完整的参数信息
office_workflow_validator({
    "workflow_type": "file_organization",
    "parameters": {
        "source_directory": "/input/reports/2024/",
        "target_directory": "/archive/reports/2024/",
        "file_patterns": ["*.pdf", "*.xlsx", "*.docx"],
        "organization_rules": {
            "by_date": "monthly",
            "by_type": "extension",
            "by_department": "prefix"
        },
        "backup_enabled": True,
        "dry_run": True
    },
    "context": "详细的归档规则和配置"
})
```

### ⚠️ 风险等级处理
```python
result = await office_workflow_validator({...})

if "低风险" in result:
    # 可以直接执行
    pass
elif "中等风险" in result:
    # 需要确认和用户同意
    pass
elif "高风险" in result:
    # 必须修改参数或停止操作
    pass
```

## 特定场景指南

### 📄 PDF合并最佳实践
```python
office_workflow_validator({
    "workflow_type": "pdf_merge",
    "parameters": {
        "files": ["cover.pdf", "toc.pdf", "content.pdf", "appendix.pdf"],
        "output_name": "2024-01-15_产品手册_v2.1.pdf",
        "page_settings": {
            "size": "A4",
            "orientation": "portrait",
            "margin": "normal"
        },
        "bookmark_generation": True,
        "table_of_contents": True
    },
    "context": "产品用户手册制作 - 标准企业格式"
})
```

### 📁 文件整理策略
```python
office_workflow_validator({
    "workflow_type": "file_organization",
    "parameters": {
        "source_location": "/shared/project_files/",
        "organization_strategy": "hierarchical",
        "folder_structure": {
            "year": "2024",
            "quarter": "Q1",
            "project": "customer_analytics",
            "document_type": ["requirements", "design", "testing", "reports"]
        },
        "naming_rules": {
            "prefix": "project_code",
            "date_format": "YYYY-MM-DD",
            "version_format": "vN.N",
            "separator": "_"
        },
        "conflict_resolution": "interactive"
    },
    "context": "项目文档标准化整理"
})
```

### 📧 邮件自动化规范
```python
office_workflow_validator({
    "workflow_type": "email_automation",
    "parameters": {
        "campaign_type": "business_report",
        "recipient_management": {
            "source": "crm_system",
            "segmentation": "department",
            "opt_out_handling": True,
            "bounce_handling": True
        },
        "content_template": {
            "personalization": True,
            "branding": "corporate_standard",
            "legal_disclaimer": True,
            "unsubscribe_link": True
        },
        "sending_schedule": {
            "frequency": "weekly",
            "day": "monday",
            "time": "09:00",
            "timezone": "UTC+8"
        },
        "compliance_checks": {
            "spam_check": True,
            "content_filter": True,
            "rate_limiting": True
        }
    },
    "context": "合规的企业邮件营销系统"
})
```

### 📊 报告生成流程
```python
office_workflow_validator({
    "workflow_type": "report_generation",
    "parameters": {
        "report_type": "executive_summary",
        "data_collection": {
            "sources": ["erp_system", "crm_database", "financial_system"],
            "extraction_method": "api_calls",
            "data_validation": True,
            "error_handling": "skip_and_notify"
        },
        "template_engine": {
            "type": "jinja2",
            "version": "v3.0",
            "customization": "department_specific",
            "localization": "zh_cn"
        },
        "output_generation": {
            "formats": ["pdf", "excel", "powerpoint"],
            "quality": "high",
            "charts": True,
            "interactive_elements": False
        },
        "distribution": {
            "method": "secure_email",
            "recipients": ["ceo", "cfo", "department_heads"],
            "scheduling": "auto",
            "notification": True
        }
    },
    "context": "高管层决策支持报告"
})
```

## 错误处理

### ❌ 验证失败处理
```python
result = await office_workflow_validator({...})

if result.startswith("Error:"):
    error_details = result.split("\n")[1:]  # 获取详细错误信息
    
    # 分析错误类型
    if "数据源" in result:
        # 检查数据源连接和权限
        pass
    elif "命名规范" in result:
        # 修正命名规则
        pass
    elif "数量限制" in result:
        # 减少批量操作数量
        pass
```

### ⚠️ 警告信息处理
```python
if "警告" in result:
    # 提取警告内容
    warnings = [line.strip() for line in result.split('\n') if '警告' in line]
    
    # 根据警告调整参数
    for warning in warnings:
        if "性能影响" in warning:
            # 优化性能参数
            pass
        elif "安全风险" in warning:
            # 增加安全措施
            pass
```

## 💡 专业建议

1. **渐进式验证**：先小批量测试，再大规模验证
2. **详细参数**：提供越详细的参数，验证结果越准确
3. **上下文说明**：清晰的业务上下文有助于智能判断
4. **风险评估**：始终关注验证结果中的风险等级
5. **合规优先**：企业环境中，合规性比效率更重要
6. **备份策略**：重要操作前先创建备份点
7. **监控反馈**：建立验证结果的监控和反馈机制

记住：**好的流程验证是成功的一半！** ⚙️