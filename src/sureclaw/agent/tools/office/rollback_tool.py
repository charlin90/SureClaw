"""
办公操作回滚工具 - 提供智能回滚和恢复功能
"""

import shutil
import json
import time
from pathlib import Path
from typing import Any, List, Dict, Optional
from dataclasses import dataclass, asdict
from datetime import datetime

from nanobot.agent.tools.base import Tool

@dataclass
class Checkpoint:
    """操作检查点"""
    operation_id: str
    timestamp: str
    original_state: Dict[str, Any]
    operation_type: str
    parameters: Dict[str, Any]
    affected_files: List[str]

@dataclass 
class RollbackResult:
    """回滚结果"""
    success: bool
    restored_files: List[str]
    failed_restores: List[Dict[str, str]]
    checkpoint_id: str
    failed_step: str
    message: str

class OfficeRollbackTool(Tool):
    """办公操作回滚工具 - 智能回滚和状态恢复"""
    
    def __init__(self, workspace: Optional[Path] = None):
        self.workspace = workspace or Path.cwd()
        self.checkpoints_dir = self.workspace / ".sureclaw" / "checkpoints"
        self.checkpoints_dir.mkdir(parents=True, exist_ok=True)
    
    @property
    def name(self) -> str:
        return "office_rollback"
    
    @property
    def description(self) -> str:
        return "创建操作检查点，在操作失败时智能回滚到原始状态"
    
    @property
    def parameters(self) -> Dict[str, Any]:
        return {
            "type": "object",
            "properties": {
                "action": {
                    "type": "string",
                    "enum": ["create_checkpoint", "rollback", "list_checkpoints", "cleanup"],
                    "description": "回滚操作类型"
                },
                "operation_id": {
                    "type": "string",
                    "description": "操作ID"
                },
                "operation_type": {
                    "type": "string",
                    "description": "操作类型，如pdf_merge, file_organization等"
                },
                "files": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "受影响的文件列表"
                },
                "parameters": {
                    "type": "object",
                    "description": "操作参数"
                },
                "failed_step": {
                    "type": "string",
                    "description": "失败的步骤描述"
                },
                "max_age_days": {
                    "type": "integer",
                    "description": "清理多少天前的检查点",
                    "default": 7
                }
            },
            "required": ["action"]
        }
    
    async def execute(self, action: str, operation_id: str = "", operation_type: str = "", 
                     files: List[str] = None, parameters: Dict[str, Any] = None,
                     failed_step: str = "", max_age_days: int = 7, **kwargs) -> str:
        """执行回滚操作"""
        try:
            if action == "create_checkpoint":
                return self._create_checkpoint(operation_id, operation_type, files or [], parameters or {})
            elif action == "rollback":
                return self._rollback_operation(operation_id, failed_step)
            elif action == "list_checkpoints":
                return self._list_checkpoints()
            elif action == "cleanup":
                return self._cleanup_old_checkpoints(max_age_days)
            else:
                return f"Error: 不支持的操作类型: {action}"
                
        except Exception as e:
            return f"Error: 回滚操作执行失败: {str(e)}"
    
    def _create_checkpoint(self, operation_id: str, operation_type: str, 
                          files: List[str], parameters: Dict[str, Any]) -> str:
        """创建操作检查点"""
        if not operation_id:
            operation_id = f"{operation_type}_{int(time.time())}"
        
        checkpoint = Checkpoint(
            operation_id=operation_id,
            timestamp=datetime.now().isoformat(),
            original_state={},
            operation_type=operation_type,
            parameters=parameters,
            affected_files=files
        )
        
        # 收集文件原始状态
        critical_files = []
        for file_path in files:
            try:
                path_obj = Path(file_path)
                if path_obj.exists():
                    stat = path_obj.stat()
                    file_info = {
                        'path': str(path_obj.absolute()),
                        'size': stat.st_size,
                        'mtime': stat.st_mtime,
                        'is_critical': self._is_critical_file(file_path),
                        'backup_path': None
                    }
                    
                    # 关键文件创建备份
                    if file_info['is_critical']:
                        backup_path = self._create_backup(file_path, operation_id)
                        file_info['backup_path'] = backup_path
                    
                    checkpoint.original_state[file_path] = file_info
                    
                    if file_info['is_critical']:
                        critical_files.append(file_path)
                        
            except Exception as e:
                print(f"Warning: 无法获取文件信息 {file_path}: {e}")
        
        # 保存检查点
        checkpoint_file = self.checkpoints_dir / f"{operation_id}.json"
        with open(checkpoint_file, 'w', encoding='utf-8') as f:
            json.dump(asdict(checkpoint), f, ensure_ascii=False, indent=2)
        
        critical_info = f"（包含{len(critical_files)}个关键文件备份）" if critical_files else ""
        return f"✅ 检查点创建成功: {operation_id}{critical_info}\n受影响文件: {len(files)}个"
    
    def _rollback_operation(self, operation_id: str, failed_step: str) -> str:
        """回滚操作"""
        checkpoint_file = self.checkpoints_dir / f"{operation_id}.json"
        
        if not checkpoint_file.exists():
            return f"Error: 检查点不存在: {operation_id}"
        
        try:
            with open(checkpoint_file, 'r', encoding='utf-8') as f:
                checkpoint_data = json.load(f)
            
            checkpoint = Checkpoint(**checkpoint_data)
            
            restored_files = []
            failed_restores = []
            
            # 按原始状态恢复文件
            for file_path, original_info in checkpoint.original_state.items():
                try:
                    current_path = Path(file_path)
                    
                    # 如果文件被修改，尝试恢复
                    if current_path.exists():
                        current_stat = current_path.stat()
                        if (current_stat.st_size != original_info['size'] or 
                            current_stat.st_mtime != original_info['mtime']):
                            
                            # 如果有备份，从备份恢复
                            if original_info.get('backup_path'):
                                backup_path = Path(original_info['backup_path'])
                                if backup_path.exists():
                                    shutil.copy2(backup_path, current_path)
                                    restored_files.append(file_path)
                                else:
                                    failed_restores.append({
                                        'file': file_path,
                                        'error': '备份文件不存在'
                                    })
                            else:
                                # 没有备份，记录警告
                                failed_restores.append({
                                    'file': file_path,
                                    'error': '文件已修改但无备份，无法恢复'
                                })
                    
                    # 如果文件被删除但原本存在，尝试恢复
                    elif not current_path.exists() and original_info.get('backup_path'):
                        backup_path = Path(original_info['backup_path'])
                        if backup_path.exists():
                            # 确保父目录存在
                            current_path.parent.mkdir(parents=True, exist_ok=True)
                            shutil.copy2(backup_path, current_path)
                            restored_files.append(file_path)
                        else:
                            failed_restores.append({
                                'file': file_path,
                                'error': '备份文件不存在，无法恢复'
                            })
                    
                except Exception as e:
                    failed_restores.append({
                        'file': file_path,
                        'error': str(e)
                    })
                    print(f"Error restoring {file_path}: {e}")
            
            # 创建回滚记录
            rollback_record = {
                'operation_id': operation_id,
                'rollback_time': datetime.now().isoformat(),
                'failed_step': failed_step,
                'restored_files': restored_files,
                'failed_restores': failed_restores,
                'success': len(failed_restores) == 0
            }
            
            # 保存回滚记录
            rollback_file = self.checkpoints_dir / f"{operation_id}_rollback.json"
            with open(rollback_file, 'w', encoding='utf-8') as f:
                json.dump(rollback_record, f, ensure_ascii=False, indent=2)
            
            # 返回结果
            if failed_restores:
                failed_info = f"\n❌ 恢复失败: {len(failed_restores)}个文件"
                for failure in failed_restores[:3]:  # 只显示前3个
                    failed_info += f"\n  • {failure['file']}: {failure['error']}"
                if len(failed_restores) > 3:
                    failed_info += f"\n  ... 还有{len(failed_restores) - 3}个文件恢复失败"
            else:
                failed_info = ""
            
            return f"✅ 回滚完成: {operation_id}\n📁 成功恢复: {len(restored_files)}个文件{failed_info}"
            
        except Exception as e:
            return f"Error: 回滚失败: {str(e)}"
    
    def _list_checkpoints(self) -> str:
        """列出所有检查点"""
        try:
            checkpoint_files = list(self.checkpoints_dir.glob("*.json"))
            checkpoint_files = [f for f in checkpoint_files if not f.name.endswith("_rollback.json")]
            
            if not checkpoint_files:
                return "ℹ️ 没有可用的检查点"
            
            result = "📋 可用检查点:\n"
            
            for checkpoint_file in sorted(checkpoint_files, key=lambda x: x.stat().st_mtime, reverse=True)[:10]:
                try:
                    with open(checkpoint_file, 'r', encoding='utf-8') as f:
                        checkpoint_data = json.load(f)
                    
                    operation_id = checkpoint_data['operation_id']
                    operation_type = checkpoint_data['operation_type']
                    timestamp = checkpoint_data['timestamp']
                    affected_files = len(checkpoint_data['affected_files'])
                    
                    # 检查是否有回滚记录
                    rollback_file = checkpoint_file.with_name(f"{operation_id}_rollback.json")
                    has_rollback = rollback_file.exists()
                    
                    status = "✅ 已回滚" if has_rollback else "⏳ 可用"
                    
                    result += f"\n{status} {operation_id}\n"
                    result += f"  类型: {operation_type}\n"
                    result += f"  时间: {timestamp[:19]}\n"
                    result += f"  文件: {affected_files}个\n"
                    
                except Exception as e:
                    result += f"\n❌ 检查点 {checkpoint_file.name} 读取失败: {e}\n"
            
            if len(checkpoint_files) > 10:
                result += f"\n... 还有{len(checkpoint_files) - 10}个检查点"
            
            return result
            
        except Exception as e:
            return f"Error: 列出检查点失败: {str(e)}"
    
    def _cleanup_old_checkpoints(self, max_age_days: int) -> str:
        """清理旧的检查点"""
        try:
            current_time = time.time()
            max_age_seconds = max_age_days * 24 * 60 * 60
            
            removed_count = 0
            total_size_freed = 0
            
            # 查找所有检查点文件
            for checkpoint_file in self.checkpoints_dir.glob("*.json"):
                try:
                    file_age = current_time - checkpoint_file.stat().st_mtime
                    
                    if file_age > max_age_seconds:
                        file_size = checkpoint_file.stat().st_size
                        checkpoint_file.unlink()
                        removed_count += 1
                        total_size_freed += file_size
                        
                        # 同时删除对应的回滚文件
                        if checkpoint_file.name.endswith(".json") and not checkpoint_file.name.endswith("_rollback.json"):
                            rollback_file = checkpoint_file.with_name(checkpoint_file.name.replace(".json", "_rollback.json"))
                            if rollback_file.exists():
                                total_size_freed += rollback_file.stat().st_size
                                rollback_file.unlink()
                                
                except Exception as e:
                    print(f"Warning: 清理文件失败 {checkpoint_file}: {e}")
            
            size_mb = total_size_freed / 1024 / 1024
            return f"✅ 清理完成: 删除{removed_count}个检查点，释放{size_mb:.1f}MB空间"
            
        except Exception as e:
            return f"Error: 清理检查点失败: {str(e)}"
    
    def _is_critical_file(self, file_path: str) -> bool:
        """判断是否为关键文件"""
        critical_patterns = [
            '*备份*', '*backup*', '*重要*', '*模板*', '*template*',
            '*原始*', '*original*', '*归档*', '*archive*', '*config*',
            '*.config', '*.conf', '*.ini', '*.json', '*.xml', '*.yaml', '*.yml'
        ]
        
        filename = Path(file_path).name.lower()
        
        for pattern in critical_patterns:
            if fnmatch.fnmatch(filename, pattern.lower()):
                return True
        
        return False
    
    def _create_backup(self, file_path: str, operation_id: str) -> str:
        """为关键文件创建备份"""
        try:
            source_path = Path(file_path)
            if not source_path.exists():
                return ""
            
            # 创建备份目录
            backup_dir = self.checkpoints_dir / "backups" / operation_id
            backup_dir.mkdir(parents=True, exist_ok=True)
            
            # 生成备份文件名
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            backup_name = f"{source_path.stem}_{timestamp}{source_path.suffix}"
            backup_path = backup_dir / backup_name
            
            # 创建备份
            shutil.copy2(source_path, backup_path)
            
            return str(backup_path)
            
        except Exception as e:
            print(f"Warning: 创建备份失败 {file_path}: {e}")
            return ""