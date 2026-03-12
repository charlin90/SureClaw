# SureClaw - 轻量级可靠办公自动化助手

基于nanobot的办公场景专业化增强版，提供企业级的办公自动化安全保障。

## 🎯 核心特性

### 🛡️ 办公文件安全检查
- **文件类型验证**: 只允许办公相关文件类型
- **命名规范检查**: 检测特殊字符、日期格式、版本号
- **批量操作安全**: 数量限制、大小检查、重复检测
- **关键文件保护**: 自动识别和保护重要文件

### ⚙️ 业务流程验证
- **PDF合并验证**: 方向一致性、格式检查、命名规范
- **文件整理验证**: 命名混乱度、重复文件、版本冲突
- **邮件自动化验证**: 数量限制、路径安全、规则复杂度
- **报告生成验证**: 数据源有效性、格式兼容性

### 🔄 智能操作回滚
- **检查点创建**: 操作前自动创建状态快照
- **智能回滚**: 失败时自动恢复到原始状态
- **备份机制**: 关键文件自动备份保护
- **渐进式执行**: 测试批次→用户确认→全量执行

### 📊 审计监控和报告
- **操作审计**: 详细记录所有办公操作
- **性能监控**: 实时跟踪执行时间和错误率
- **安全告警**: 高风险操作实时通知
- **日报生成**: 自动生成操作统计报告

## 🚀 快速开始

### 安装和启动

```bash
# 进入SureClaw目录
cd sureclaw

# 启动SureClaw
python main.py

# 或使用CLI命令
python -m sureclaw status
```

### 基本使用示例

#### 1. 文件批量处理安全检查
```python
# 检查文件是否符合办公安全要求
office_file_safety_check({
    "files": ["report1.pdf", "data.xlsx", "summary.docx"],
    "operation": "organize",
    "context": "月度报告整理"
})
```

#### 2. PDF合并业务流程验证
```python
# 验证PDF合并操作的合理性
office_workflow_validator({
    "workflow_type": "pdf_merge",
    "parameters": {
        "files": ["report_*.pdf"],
        "output_name": "2024-01-15_月度报告合并.pdf"
    }
})
```

#### 3. 创建操作检查点
```python
# 为重要操作创建检查点，以便失败时回滚
office_rollback({
    "action": "create_checkpoint",
    "operation_id": "batch_rename_001",
    "operation_type": "file_rename",
    "files": ["file1.txt", "file2.txt", "file3.txt"]
})
```

#### 4. 查看操作审计报告
```python
# 查看今日操作统计
office_audit({
    "action": "get_daily_report",
    "date": "2024-01-15"
})

# 查看性能摘要
office_audit({
    "action": "get_performance_summary"
})
```

## 🏢 企业级安全特性

### 生产环境适配
- **多用户支持**: 基于nanobot的会话管理
- **权限控制**: 严格的用户白名单机制
- **审计合规**: 完整的操作日志和报告
- **性能保障**: 渐进式执行和资源监控

### 高可用性保障
- **故障隔离**: 单操作失败不影响其他任务
- **自动恢复**: 失败时自动回滚和清理
- **资源保护**: 防止系统资源耗尽
- **监控告警**: 实时状态监控和异常告警

## 🔧 工具详情

### office_file_safety_check
文件安全检查工具，确保文件操作符合办公场景安全要求。

**参数:**
- `files`: 文件路径列表
- `operation`: 操作类型 (read/write/delete/rename/organize/merge)
- `context`: 操作上下文

**功能:**
- 文件类型白名单验证
- 命名规范检查
- 批量操作安全检查
- 关键文件保护

### office_workflow_validator
业务流程验证工具，验证办公场景下的业务逻辑正确性。

**参数:**
- `workflow_type`: 工作流类型 (pdf_merge/file_organization/email_automation/report_generation)
- `parameters`: 工作流参数
- `context`: 业务上下文

**功能:**
- PDF合并流程验证
- 文件整理逻辑验证
- 邮件自动化规则验证
- 报告生成流程验证

### office_rollback
操作回滚工具，提供智能回滚和状态恢复功能。

**参数:**
- `action`: 操作类型 (create_checkpoint/rollback/list_checkpoints/cleanup)
- `operation_id`: 操作ID
- `files`: 受影响的文件列表
- `failed_step`: 失败的步骤描述

**功能:**
- 操作前状态快照
- 智能回滚恢复
- 检查点管理
- 备份文件管理

### office_audit
审计监控工具，提供操作审计和性能监控功能。

**参数:**
- `action`: 操作类型 (log_operation/get_summary/get_daily_report/get_performance_summary/cleanup_old_logs)
- `operation_data`: 操作数据
- `date`: 日期

**功能:**
- 操作日志记录
- 性能指标监控
- 安全告警通知
- 统计报告生成

## 📊 安全效果

| 安全维度 | 保障措施 | 效果预期 |
|---------|---------|---------|
| **文件安全** | 类型验证+命名规范+批量检查 | 99.9%防止误操作 |
| **业务逻辑** | 流程验证+渐进执行+用户确认 | 95%减少业务错误 |
| **错误恢复** | 智能回滚+备份机制+状态追踪 | 90%减少数据损失 |
| **生产稳定** | 性能监控+资源保护+故障隔离 | 99.5%系统可用性 |

## 🛠️ 开发说明

SureClaw完全基于nanobot的模块化架构设计，实现了零侵入式的功能扩展：

1. **无需修改nanobot代码**: 所有功能通过工具注册机制集成
2. **完全向后兼容**: nanobot的所有功能保持不变
3. **模块化设计**: 每个安全工具都是独立的模块
4. **可配置性**: 可以根据需要启用/禁用特定功能

## 📋 最佳实践

### 办公自动化流程
1. **安全检查**: 所有操作前先进行文件安全检查
2. **业务验证**: 复杂操作前进行业务流程验证
3. **检查点创建**: 重要操作前创建检查点
4. **渐进执行**: 大批量操作采用渐进式执行
5. **审计记录**: 所有操作都记录审计日志

### 安全使用建议
- 定期查看审计报告了解系统使用情况
- 根据安全检查结果调整操作参数
- 对关键业务操作强制使用检查点机制
- 及时处理安全告警和异常通知

## 🔗 与nanobot的关系

SureClaw是nanobot的办公场景专业化增强版：

- **基础架构**: 完全复用nanobot的成熟架构
- **安全增强**: 在nanobot基础上增加办公专业化安全机制
- **功能扩展**: 通过模块化工具实现零侵入式功能扩展
- **生态兼容**: 与nanobot的所有功能和插件完全兼容

基于nanobot的优秀设计，SureClaw为企业办公场景提供了生产级的安全保障和专业化功能。