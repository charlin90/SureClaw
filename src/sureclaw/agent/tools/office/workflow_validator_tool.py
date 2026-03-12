"""
办公业务流程验证工具 - 验证办公场景下的业务逻辑正确性
"""

import re
import json
import hashlib
from pathlib import Path
from typing import Any, List, Dict, Optional
from dataclasses import dataclass
from datetime import datetime

from nanobot.agent.tools.base import Tool

@dataclass
class BusinessValidationResult:
    """业务验证结果"""
    is_valid: bool
    reason: str = ""
    suggestion: str = ""
    warning: str = ""
    details: Optional[Dict[str, Any]] = None

class OfficeWorkflowValidatorTool(Tool):
    """办公业务流程验证工具 - 确保业务逻辑符合办公场景要求"""
    
    def __init__(self, workspace: Optional[Path] = None):
        self.workspace = workspace
    
    @property
    def name(self) -> str:
        return "office_workflow_validator"
    
    @property
    def description(self) -> str:
        return "验证办公业务流程的正确性，包括PDF合并、文件整理、邮件自动化等操作的逻辑验证"
    
    @property
    def parameters(self) -> Dict[str, Any]:
        return {
            "type": "object",
            "properties": {
                "workflow_type": {
                    "type": "string",
                    "enum": ["pdf_merge", "file_organization", "email_automation", "report_generation"],
                    "description": "工作流类型"
                },
                "parameters": {
                    "type": "object",
                    "description": "工作流参数"
                },
                "context": {
                    "type": "string",
                    "description": "业务上下文信息"
                }
            },
            "required": ["workflow_type", "parameters"]
        }
    
    async def execute(self, workflow_type: str, parameters: Dict[str, Any], context: str = "", **kwargs) -> str:
        """执行业务流程验证"""
        try:
            if workflow_type == "pdf_merge":
                return self._validate_pdf_merge_workflow(parameters, context)
            elif workflow_type == "file_organization":
                return self._validate_file_organization_workflow(parameters, context)
            elif workflow_type == "email_automation":
                return self._validate_email_automation_workflow(parameters, context)
            elif workflow_type == "report_generation":
                return self._validate_report_generation_workflow(parameters, context)
            else:
                return f"Error: 不支持的工作流类型: {workflow_type}"
                
        except Exception as e:
            return f"Error: 业务流程验证失败: {str(e)}"
    
    def _validate_pdf_merge_workflow(self, params: Dict[str, Any], context: str) -> str:
        """验证PDF合并业务流程"""
        files = params.get('files', [])
        output_name = params.get('output_name', '')
        
        if not files:
            return "Error: PDF合并需要指定输入文件"
        
        if not output_name:
            return "Error: PDF合并需要指定输出文件名"
        
        # 检查文件一致性
        pdf_files = [f for f in files if f.lower().endswith('.pdf')]
        if len(pdf_files) != len(files):
            non_pdf = [f for f in files if not f.lower().endswith('.pdf')]
            return f"Error: PDF合并只能处理PDF文件，发现{len(non_pdf)}个非PDF文件"
        
        # 检查页面方向一致性（简化版）
        if len(files) > 1:
            # 这里可以添加更复杂的PDF属性检查
            warnings = []
            
            # 检查文件名是否暗示了方向
            landscape_indicators = ['横向', 'landscape', 'wide']
            portrait_indicators = ['纵向', 'portrait', 'normal']
            
            landscape_count = 0
            portrait_count = 0
            
            for file_path in files:
                filename = Path(file_path).stem.lower()
                if any(indicator in filename for indicator in landscape_indicators):
                    landscape_count += 1
                elif any(indicator in indicator for indicator in portrait_indicators):
                    portrait_count += 1
            
            if landscape_count > 0 and portrait_count > 0:
                warnings.append("检测到横向和纵向页面混合，可能影响合并效果")
        
        # 检查输出文件名规范
        if not re.search(r'\d{4}[-_]\d{1,2}[-_]\d{1,2}', output_name):
            warning_msg = "输出文件名缺少日期标识，建议包含日期如: 2024-01-15_合并报告.pdf"
            if warnings:
                warnings.append(warning_msg)
            else:
                warnings = [warning_msg]
        
        # 检查文件数量合理性
        if len(files) > 50:
            warnings.append(f"合并文件数量较多({len(files)}个)，可能耗时较长")
        
        # 生成验证报告
        validation_result = {
            "workflow_type": "pdf_merge",
            "validation_status": "passed",
            "input_files": len(files),
            "output_name": output_name,
            "warnings": warnings,
            "suggestions": [
                "确认所有PDF文件页面方向一致",
                "建议在输出文件名中包含日期",
                "大量文件合并建议分批处理"
            ]
        }
        
        if warnings:
            return f"✅ PDF合并验证通过\n\n⚠️ 注意事项:\n" + "\n".join(f"• {warning}" for warning in warnings)
        else:
            return "✅ PDF合并验证通过，可以安全执行"
    
    def _validate_file_organization_workflow(self, params: Dict[str, Any], context: str) -> str:
        """验证文件整理业务流程"""
        source_files = params.get('source_files', [])
        target_structure = params.get('target_structure', 'auto')
        
        if not source_files:
            return "Error: 文件整理需要指定源文件"
        
        # 分析命名模式
        naming_patterns = {'date': 0, 'version': 0, 'project': 0, 'random': 0}
        
        for file_path in source_files:
            filename = Path(file_path).stem
            
            # 检测日期模式
            if re.search(r'\d{4}[-_]\d{1,2}[-_]\d{1,2}', filename):
                naming_patterns['date'] += 1
            # 检测版本模式
            elif re.search(r'[vV]\d+(\.\d+)*', filename):
                naming_patterns['version'] += 1
            # 检测项目编号模式
            elif re.search(r'[A-Z]{2,}\d+', filename):
                naming_patterns['project'] += 1
            else:
                naming_patterns['random'] += 1
        
        # 计算混乱度
        total_files = len(source_files)
        chaos_ratio = naming_patterns['random'] / total_files if total_files > 0 else 0
        
        warnings = []
        suggestions = []
        
        if chaos_ratio > 0.5:
            warnings.append(f"文件命名混乱度较高({chaos_ratio:.1%})，可能影响自动分类效果")
            suggestions.append("建议先批量重命名文件，建立统一的命名规范")
        
        # 检测重复文件（基于文件名）
        seen_names = set()
        duplicates = []
        for file_path in source_files:
            name = Path(file_path).name
            if name in seen_names:
                duplicates.append(file_path)
            else:
                seen_names.add(name)
        
        if duplicates:
            warnings.append(f"检测到{len(duplicates)}个重复文件名")
            suggestions.append("建议先清理重复文件，避免整理后仍存在冗余")
        
        # 检测文件类型分布
        type_distribution = {}
        for file_path in source_files:
            ext = Path(file_path).suffix.lower()
            type_distribution[ext] = type_distribution.get(ext, 0) + 1
        
        if len(type_distribution) > 5:
            warnings.append(f"文件类型较多({len(type_distribution)}种)，建议按类型分类")
        
        # 生成验证报告
        if warnings:
            return f"✅ 文件整理验证通过\n\n⚠️ 注意事项:\n" + "\n".join(f"• {warning}" for warning in warnings) + "\n\n💡 建议:\n" + "\n".join(f"• {suggestion}" for suggestion in suggestions)
        else:
            return "✅ 文件整理验证通过，可以安全执行"
    
    def _validate_email_automation_workflow(self, params: Dict[str, Any], context: str) -> str:
        """验证邮件自动化业务流程"""
        criteria = params.get('criteria', {})
        actions = params.get('actions', [])
        download_path = params.get('download_path', '')
        
        warnings = []
        suggestions = []
        
        # 检查下载路径安全性
        if download_path:
            path_obj = Path(download_path)
            if path_obj.is_absolute():
                # 确保在工作区内
                if self.workspace:
                    try:
                        path_obj.resolve().relative_to(self.workspace.resolve())
                    except ValueError:
                        return "Error: 下载路径必须在SureClaw工作区内"
        
        # 检查邮件数量限制
        limit = criteria.get('limit', 0)
        if limit > 1000:
            return "Error: 单次处理邮件数量不能超过1000封"
        elif limit > 500:
            warnings.append(f"邮件数量较多({limit}封)，处理时间较长")
            suggestions.append("建议分批处理，每批不超过500封")
        
        # 检查日期范围
        date_range = criteria.get('date_range', {})
        if date_range:
            start_date = date_range.get('start')
            end_date = date_range.get('end')
            
            if start_date and end_date:
                try:
                    start = datetime.fromisoformat(start_date)
                    end = datetime.fromisoformat(end_date)
                    days_diff = (end - start).days
                    
                    if days_diff > 365:
                        return "Error: 日期范围不能超过1年"
                    elif days_diff > 180:
                        warnings.append(f"日期范围较大({days_diff}天)，数据量可能较多")
                        suggestions.append("建议缩小日期范围，分多次操作")
                except ValueError:
                    return "Error: 日期格式无效，请使用ISO格式(YYYY-MM-DD)"
        
        # 检查动作安全性
        for action in actions:
            action_type = action.get('type', '')
            
            if action_type == 'delete':
                return "Error: 邮件自动化不允许执行删除操作"
            
            if action_type == 'move':
                target_folder = action.get('target_folder', '')
                if 'deleted' in target_folder.lower() or '垃圾' in target_folder:
                    return "Error: 不允许自动移动到删除/垃圾文件夹"
            
            if action_type == 'mark_read' and len(actions) > 5:
                warnings.append("标记已读操作较多，可能影响邮件状态管理")
        
        # 检查规则复杂度
        conditions = criteria.get('conditions', [])
        if len(conditions) > 10:
            return "Error: 规则条件过多(>10个)，建议简化"
        elif len(conditions) > 5:
            warnings.append("规则条件较多，可能影响执行效率")
            suggestions.append("建议简化规则，拆分为多个简单规则")
        
        # 生成验证报告
        if warnings:
            return f"✅ 邮件自动化验证通过\n\n⚠️ 注意事项:\n" + "\n".join(f"• {warning}" for warning in warnings) + "\n\n💡 建议:\n" + "\n".join(f"• {suggestion}" for suggestion in suggestions)
        else:
            return "✅ 邮件自动化验证通过，可以安全执行"
    
    def _validate_report_generation_workflow(self, params: Dict[str, Any], context: str) -> str:
        """验证报告生成业务流程"""
        data_sources = params.get('data_sources', [])
        template = params.get('template', '')
        output_format = params.get('output_format', 'pdf')
        
        if not data_sources:
            return "Error: 报告生成需要指定数据源"
        
        warnings = []
        suggestions = []
        
        # 检查数据源有效性
        invalid_sources = []
        for source in data_sources:
            if not Path(source).exists():
                invalid_sources.append(source)
        
        if invalid_sources:
            return f"Error: {len(invalid_sources)}个数据源不存在: {invalid_sources[:3]}"
        
        # 检查数据源类型
        data_types = set()
        for source in data_sources:
            ext = Path(source).suffix.lower()
            if ext in ['.xlsx', '.xls', '.csv']:
                data_types.add('spreadsheet')
            elif ext in ['.pdf', '.doc', '.docx']:
                data_types.add('document')
            elif ext in ['.json', '.xml']:
                data_types.add('structured')
            else:
                data_types.add('other')
        
        if len(data_types) > 2:
            warnings.append(f"数据源类型较多({len(data_types)}种)，可能需要额外处理")
            suggestions.append("建议统一数据格式，或使用专业数据处理工具")
        
        # 检查输出格式
        if output_format not in ['pdf', 'docx', 'html']:
            warnings.append(f"输出格式'{output_format}'可能不被广泛支持")
            suggestions.append("建议使用PDF、DOCX或HTML格式")
        
        # 检查模板（如果有）
        if template:
            if not Path(template).exists():
                return f"Error: 模板文件不存在: {template}"
            
            template_ext = Path(template).suffix.lower()
            if template_ext not in ['.docx', '.dotx', '.html', '.htm']:
                warnings.append(f"模板格式'{template_ext}'可能不被支持")
        
        # 生成验证报告
        if warnings:
            return f"✅ 报告生成验证通过\n\n⚠️ 注意事项:\n" + "\n".join(f"• {warning}" for warning in warnings) + "\n\n💡 建议:\n" + "\n".join(f"• {suggestion}" for suggestion in suggestions)
        else:
            return "✅ 报告生成验证通过，可以安全执行"