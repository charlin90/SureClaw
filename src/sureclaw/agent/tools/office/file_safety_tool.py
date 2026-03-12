"""
办公文件安全检查工具 - 提供专业化的文件操作安全验证
"""

import re
import fnmatch
from pathlib import Path
from typing import Any, List, Dict, Optional
from dataclasses import dataclass

from nanobot.agent.tools.base import Tool

@dataclass
class ValidationResult:
    """验证结果"""
    is_valid: bool
    reason: str = ""
    suggestion: str = ""
    warning: str = ""
    details: Optional[Dict[str, Any]] = None

@dataclass 
class SafetyReport:
    """安全检查报告"""
    level: str  # SAFE, WARNING, CONFIRM, DANGER
    reason: str
    suggestion: str
    details: Optional[Dict[str, Any]] = None

class OfficeFileSafetyTool(Tool):
    """办公文件安全检查工具 - 确保文件操作符合办公场景安全要求"""
    
    # 允许的文件类型
    ALLOWED_OFFICE_TYPES = {
        # 文档类
        '.doc', '.docx', '.pdf', '.txt', '.rtf', '.odt', '.wps',
        # 表格类  
        '.xls', '.xlsx', '.csv', '.ods', '.et',
        # 演示类
        '.ppt', '.pptx', '.odp', '.dps',
        # 图片类
        '.jpg', '.jpeg', '.png', '.gif', '.bmp', '.tiff', '.svg', '.ico',
        # 压缩包
        '.zip', '.rar', '.7z', '.tar', '.gz', '.bz2',
        # 其他办公相关
        '.eml', '.msg', '.vcf', '.ics', '.rtf'
    }
    
    # 风险文件类型
    RISKY_TYPES = {
        '.exe', '.bat', '.cmd', '.msi', '.dll', '.sys', '.com',
        '.scr', '.vbs', '.js', '.jar', '.app', '.deb', '.rpm'
    }
    
    # 受保护的文件模式
    PROTECTED_PATTERNS = [
        '*备份*', '*backup*', '*重要*', '*模板*', '*template*',
        '*原始*', '*original*', '*归档*', '*archive*'
    ]
    
    def __init__(self, workspace: Optional[Path] = None):
        self.workspace = workspace
    
    @property
    def name(self) -> str:
        return "office_file_safety_check"
    
    @property
    def description(self) -> str:
        return "检查文件是否符合办公场景安全要求，包括文件类型、命名规范、批量操作安全性等"
    
    @property
    def parameters(self) -> Dict[str, Any]:
        return {
            "type": "object",
            "properties": {
                "files": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "要检查的文件路径列表"
                },
                "operation": {
                    "type": "string", 
                    "enum": ["read", "write", "delete", "rename", "organize", "merge"],
                    "description": "计划执行的操作类型"
                },
                "context": {
                    "type": "string",
                    "description": "操作上下文，如'报告处理'、'文档整理'等"
                }
            },
            "required": ["files", "operation"]
        }
    
    async def execute(self, files: List[str], operation: str, context: str = "", **kwargs) -> str:
        """执行文件安全检查"""
        try:
            if not files:
                return "Error: 文件列表不能为空"
            
            results = []
            
            # 1. 文件类型检查
            type_result = self._check_file_types(files)
            if not type_result.is_valid:
                return f"文件类型检查失败: {type_result.reason}"
            if type_result.warning:
                results.append(f"警告: {type_result.warning}")
            
            # 2. 命名规范检查
            naming_result = self._check_naming_convention(files, context)
            if not naming_result.is_valid:
                return f"命名规范检查失败: {naming_result.reason}"
            if naming_result.warning:
                results.append(f"命名警告: {naming_result.warning}")
            
            # 3. 批量操作安全检查（仅针对批量操作）
            if len(files) > 1:
                batch_result = self._check_batch_safety(files, operation)
                if batch_result.level in ["DANGER", "WARNING"]:
                    return f"批量安全检查失败: {batch_result.reason}"
                if batch_result.level == "CONFIRM":
                    results.append(f"需要确认: {batch_result.reason}")
                elif batch_result.warning:
                    results.append(f"批量警告: {batch_result.warning}")
            
            # 4. 操作特定检查
            operation_result = self._check_operation_specific(files, operation)
            if not operation_result.is_valid:
                return f"操作特定检查失败: {operation_result.reason}"
            if operation_result.warning:
                results.append(f"操作警告: {operation_result.warning}")
            
            # 5. 生成最终报告
            if results:
                return f"✅ 文件安全检查通过\n\n注意事项:\n" + "\n".join(f"• {result}" for result in results)
            else:
                return "✅ 文件安全检查通过，可以安全执行操作"
                
        except Exception as e:
            return f"Error: 安全检查执行失败: {str(e)}"
    
    def _check_file_types(self, files: List[str]) -> ValidationResult:
        """检查文件类型"""
        risky_files = []
        unknown_files = []
        
        for file_path in files:
            ext = Path(file_path).suffix.lower()
            
            if ext in self.RISKY_TYPES:
                risky_files.append(file_path)
            elif ext not in self.ALLOWED_OFFICE_TYPES:
                unknown_files.append((file_path, ext))
        
        if risky_files:
            return ValidationResult(
                is_valid=False,
                reason=f"检测到{len(risky_files)}个风险文件类型: {', '.join(Path(f).suffix for f in risky_files[:3])}",
                suggestion="请确认文件安全性后再处理，或移除风险文件"
            )
        
        if unknown_files:
            unknown_exts = list(set(ext for _, ext in unknown_files))
            return ValidationResult(
                is_valid=True,
                warning=f"检测到{len(unknown_files)}个未知文件类型: {', '.join(unknown_exts[:5])}",
                suggestion="支持的类型: 文档/表格/演示文稿/图片/压缩包/邮件"
            )
        
        return ValidationResult(is_valid=True)
    
    def _check_naming_convention(self, files: List[str], context: str) -> ValidationResult:
        """检查命名规范"""
        invalid_files = []
        suggestions = []
        
        for file_path in files:
            filename = Path(file_path).name
            
            # 检查特殊字符
            invalid_chars = set(filename) & set('<>:"|?*')
            if invalid_chars:
                invalid_files.append((filename, invalid_chars))
            
            # 检查空格（Windows系统建议）
            if ' ' in filename:
                suggestions.append(f"文件名包含空格: {filename}")
            
            # 上下文特定检查
            if context and "报告" in context:
                # 报告文件应该包含日期
                if not re.search(r'\d{4}[-_]\d{1,2}[-_]\d{1,2}', filename):
                    suggestions.append(f"报告文件缺少日期标识: {filename}")
            
            # 检查版本号格式
            version_match = re.search(r'[vV]\d+', filename)
            if version_match:
                suggestions.append(f"检测到版本号: {version_match.group()}")
        
        if invalid_files:
            return ValidationResult(
                is_valid=False,
                reason=f"{len(invalid_files)}个文件包含非法字符",
                suggestion="办公文件名不能包含: < > : \" | ? *"
            )
        
        if suggestions:
            return ValidationResult(
                is_valid=True,
                warning=f"命名规范建议: {'; '.join(suggestions[:3])}",
                suggestion="建议使用清晰、规范的命名方式"
            )
        
        return ValidationResult(is_valid=True)
    
    def _check_batch_safety(self, files: List[str], operation: str) -> SafetyReport:
        """检查批量操作安全性"""
        
        # 文件数量检查
        if len(files) > 1000:
            return SafetyReport(
                level="DANGER",
                reason=f"批量操作文件数量过多({len(files)} > 1000)",
                suggestion="建议分批处理，每批不超过500个文件"
            )
        
        # 总大小检查
        total_size = 0
        existing_files = []
        for file_path in files:
            if Path(file_path).exists():
                size = Path(file_path).stat().st_size
                total_size += size
                existing_files.append((file_path, size))
        
        if total_size > 2 * 1024 * 1024 * 1024:  # 2GB
            return SafetyReport(
                level="WARNING",
                reason=f"总文件大小过大({total_size/1024/1024:.1f}MB > 2GB)",
                suggestion="大文件操作可能影响系统性能，建议分批处理"
            )
        
        # 关键文件保护检查
        protected_files = []
        for pattern in self.PROTECTED_PATTERNS:
            matches = fnmatch.filter(files, pattern)
            protected_files.extend(matches)
        
        if protected_files:
            return SafetyReport(
                level="CONFIRM",
                reason=f"检测到{len(protected_files)}个可能的重要文件",
                suggestion="这些文件可能包含重要数据，请确认是否继续操作",
                details={"protected_files": protected_files[:10]}
            )
        
        # 重复文件检测
        seen_names = set()
        duplicates = []
        for file_path in files:
            name = Path(file_path).name
            if name in seen_names:
                duplicates.append(file_path)
            else:
                seen_names.add(name)
        
        if duplicates:
            return SafetyReport(
                level="WARNING",
                reason=f"检测到{len(duplicates)}个重复文件名",
                suggestion="建议先处理重复文件，避免覆盖",
                details={"duplicates": duplicates[:5]}
            )
        
        # 操作特定风险检查
        if operation == "delete":
            return SafetyReport(
                level="CONFIRM",
                reason=f"即将删除{len(files)}个文件",
                suggestion="删除操作不可恢复，请确认是否继续"
            )
        
        if operation == "merge" and len(files) > 50:
            return SafetyReport(
                level="WARNING",
                reason=f"合并操作文件数量较多({len(files)})",
                suggestion="大量文件合并可能耗时较长，建议分批处理"
            )
        
        return SafetyReport(level="SAFE", reason="批量操作检查通过")
    
    def _check_operation_specific(self, files: List[str], operation: str) -> ValidationResult:
        """操作特定检查"""
        
        if operation == "merge":
            # 合并操作检查文件一致性
            extensions = [Path(f).suffix.lower() for f in files]
            if len(set(extensions)) > 1:
                return ValidationResult(
                    is_valid=False,
                    reason="合并操作文件类型不一致",
                    suggestion="合并操作只能处理相同类型的文件"
                )
        
        if operation == "organize":
            # 整理操作检查命名混乱程度
            naming_patterns = {'date': 0, 'version': 0, 'project': 0, 'random': 0}
            
            for file_path in files:
                filename = Path(file_path).stem
                
                if re.search(r'\d{4}[-_]\d{1,2}[-_]\d{1,2}', filename):
                    naming_patterns['date'] += 1
                elif re.search(r'[vV]\d+', filename):
                    naming_patterns['version'] += 1
                elif re.search(r'[A-Z]{2,}\d+', filename):
                    naming_patterns['project'] += 1
                else:
                    naming_patterns['random'] += 1
            
            chaos_ratio = naming_patterns['random'] / len(files)
            if chaos_ratio > 0.5:
                return ValidationResult(
                    is_valid=True,
                    warning=f"文件命名混乱度较高({chaos_ratio:.1%})",
                    suggestion="建议先批量重命名文件，建立统一的命名规范"
                )
        
        return ValidationResult(is_valid=True)