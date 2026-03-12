"""
办公审计监控工具 - 提供操作审计和性能监控功能
"""

import json
import time
import hashlib
from pathlib import Path
from typing import Any, Dict, List, Optional
from dataclasses import dataclass, asdict
from datetime import datetime
from collections import defaultdict

from nanobot.agent.tools.base import Tool

@dataclass
class OperationMetrics:
    """操作指标"""
    operation_id: str
    operation_type: str
    duration: float
    files_processed: int
    bytes_processed: int
    success: bool
    error: Optional[str] = None

@dataclass
class AuditEntry:
    """审计条目"""
    timestamp: str
    operation_id: str
    operation_type: str
    user_id: str
    channel: str
    parameters: Dict[str, Any]
    files_affected: int
    file_size_total: int
    validation_passed: bool
    warnings: List[str]
    execution_time: float
    success: bool
    error_message: Optional[str]
    rollback_performed: bool

class OfficeAuditTool(Tool):
    """办公审计监控工具 - 操作审计和性能监控"""
    
    def __init__(self, workspace: Optional[Path] = None):
        self.workspace = workspace or Path.cwd()
        self.audit_dir = self.workspace / ".sureclaw" / "audit"
        self.audit_dir.mkdir(parents=True, exist_ok=True)
        
        # 性能监控数据
        self.metrics = {
            'operation_counts': defaultdict(int),
            'operation_times': defaultdict(list),
            'error_rates': defaultdict(list),
            'file_size_histogram': defaultdict(int),
            'active_operations': {}
        }
    
    @property
    def name(self) -> str:
        return "office_audit"
    
    @property
    def description(self) -> str:
        return "记录办公操作审计日志，监控性能指标，生成安全报告"
    
    @property
    def parameters(self) -> Dict[str, Any]:
        return {
            "type": "object",
            "properties": {
                "action": {
                    "type": "string",
                    "enum": ["log_operation", "get_summary", "get_daily_report", "get_performance_summary", "cleanup_old_logs"],
                    "description": "审计操作类型"
                },
                "operation_data": {
                    "type": "object",
                    "description": "操作数据（用于记录操作）"
                },
                "date": {
                    "type": "string",
                    "description": "日期（格式：YYYY-MM-DD）"
                },
                "max_age_days": {
                    "type": "integer",
                    "description": "清理多少天前的日志",
                    "default": 30
                }
            },
            "required": ["action"]
        }
    
    async def execute(self, action: str, operation_data: Dict[str, Any] = None, 
                     date: str = "", max_age_days: int = 30, **kwargs) -> str:
        """执行审计操作"""
        try:
            if action == "log_operation":
                return self._log_operation(operation_data or {})
            elif action == "get_summary":
                return self._get_summary()
            elif action == "get_daily_report":
                return self._get_daily_report(date)
            elif action == "get_performance_summary":
                return self._get_performance_summary()
            elif action == "cleanup_old_logs":
                return self._cleanup_old_logs(max_age_days)
            else:
                return f"Error: 不支持的操作类型: {action}"
                
        except Exception as e:
            return f"Error: 审计操作执行失败: {str(e)}"
    
    def _log_operation(self, operation_data: Dict[str, Any]) -> str:
        """记录操作日志"""
        # 创建审计条目
        audit_entry = AuditEntry(
            timestamp=datetime.now().isoformat(),
            operation_id=operation_data.get('operation_id', 'unknown'),
            operation_type=operation_data.get('operation_type', 'unknown'),
            user_id=operation_data.get('user_id', 'unknown'),
            channel=operation_data.get('channel', 'unknown'),
            parameters=self._sanitize_parameters(operation_data.get('parameters', {})),
            files_affected=operation_data.get('files_affected', 0),
            file_size_total=operation_data.get('file_size_total', 0),
            validation_passed=operation_data.get('validation_passed', True),
            warnings=operation_data.get('warnings', []),
            execution_time=operation_data.get('execution_time', 0.0),
            success=operation_data.get('success', True),
            error_message=operation_data.get('error_message'),
            rollback_performed=operation_data.get('rollback_performed', False)
        )
        
        # 写入审计日志文件
        audit_file = self.audit_dir / f"audit_{datetime.now().strftime('%Y-%m-%d')}.jsonl"
        with open(audit_file, 'a', encoding='utf-8') as f:
            f.write(json.dumps(asdict(audit_entry), ensure_ascii=False) + '\n')
        
        # 高风险操作实时告警
        if self._is_high_risk_operation(operation_data):
            self._send_alert(operation_data, asdict(audit_entry))
        
        # 更新性能指标
        op_type = operation_data.get('operation_type', 'unknown')
        self.metrics['operation_counts'][op_type] += 1
        
        if operation_data.get('execution_time', 0) > 0:
            self.metrics['operation_times'][op_type].append(operation_data['execution_time'])
        
        if not operation_data.get('success', True):
            self.metrics['error_rates'][op_type].append(1)
        else:
            self.metrics['error_rates'][op_type].append(0)
        
        # 文件大小分布
        file_size = operation_data.get('file_size_total', 0)
        if file_size > 0:
            size_bucket = min(file_size // (10 * 1024 * 1024), 9)  # 10MB buckets
            self.metrics['file_size_histogram'][size_bucket] += 1
        
        return f"✅ 操作日志已记录: {audit_entry.operation_id}"
    
    def _get_summary(self) -> str:
        """获取操作摘要"""
        try:
            # 统计最近7天的数据
            summary = {
                'total_operations': 0,
                'successful_operations': 0,
                'failed_operations': 0,
                'high_risk_operations': 0,
                'rollback_operations': 0,
                'operation_types': defaultdict(int),
                'avg_execution_time': 0.0,
                'top_warnings': defaultdict(int)
            }
            
            # 读取最近7天的审计日志
            for i in range(7):
                date = (datetime.now().replace(hour=0, minute=0, second=0, microsecond=0) 
                       .replace(day=datetime.now().day - i)).strftime('%Y-%m-%d')
                
                audit_file = self.audit_dir / f"audit_{date}.jsonl"
                if audit_file.exists():
                    with open(audit_file, 'r', encoding='utf-8') as f:
                        for line in f:
                            try:
                                entry = json.loads(line.strip())
                                summary['total_operations'] += 1
                                
                                if entry.get('success', True):
                                    summary['successful_operations'] += 1
                                else:
                                    summary['failed_operations'] += 1
                                
                                if self._is_high_risk_operation_dict(entry):
                                    summary['high_risk_operations'] += 1
                                
                                if entry.get('rollback_performed', False):
                                    summary['rollback_operations'] += 1
                                
                                op_type = entry.get('operation_type', 'unknown')
                                summary['operation_types'][op_type] += 1
                                
                                # 统计警告
                                for warning in entry.get('warnings', []):
                                    summary['top_warnings'][warning] += 1
                                    
                            except json.JSONDecodeError:
                                continue
            
            # 计算平均执行时间
            if summary['total_operations'] > 0:
                total_time = 0
                count = 0
                for times in self.metrics['operation_times'].values():
                    total_time += sum(times)
                    count += len(times)
                if count > 0:
                    summary['avg_execution_time'] = total_time / count
            
            # 生成报告
            report = f"""
📊 SureClaw 操作摘要 (最近7天)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📈 总体统计:
  • 总操作数: {summary['total_operations']}
  • 成功操作: {summary['successful_operations']} ({summary['successful_operations']/max(summary['total_operations'],1)*100:.1f}%)
  • 失败操作: {summary['failed_operations']} ({summary['failed_operations']/max(summary['total_operations'],1)*100:.1f}%)
  • 高风险操作: {summary['high_risk_operations']}
  • 回滚操作: {summary['rollback_operations']}

⏱️ 性能指标:
  • 平均执行时间: {summary['avg_execution_time']:.2f}秒

📋 操作类型分布:
"""
            
            for op_type, count in sorted(summary['operation_types'].items(), key=lambda x: x[1], reverse=True)[:5]:
                report += f"  • {op_type}: {count}次\n"
            
            if summary['top_warnings']:
                report += f"\n⚠️ 常见警告:\n"
                for warning, count in sorted(summary['top_warnings'].items(), key=lambda x: x[1], reverse=True)[:3]:
                    report += f"  • {warning}: {count}次\n"
            
            return report.strip()
            
        except Exception as e:
            return f"Error: 生成摘要失败: {str(e)}"
    
    def _get_daily_report(self, date: str) -> str:
        """获取指定日期的详细报告"""
        try:
            audit_file = self.audit_dir / f"audit_{date}.jsonl"
            if not audit_file.exists():
                return f"❌ 没有找到 {date} 的审计数据"
            
            operations = []
            with open(audit_file, 'r', encoding='utf-8') as f:
                for line in f:
                    try:
                        operations.append(json.loads(line.strip()))
                    except json.JSONDecodeError:
                        continue
            
            if not operations:
                return f"ℹ️ {date} 没有操作记录"
            
            # 统计分析
            total_ops = len(operations)
            successful_ops = sum(1 for op in operations if op.get('success', True))
            failed_ops = total_ops - successful_ops
            
            operation_types = defaultdict(int)
            channels = defaultdict(int)
            file_size_total = sum(op.get('file_size_total', 0) for op in operations)
            execution_time_total = sum(op.get('execution_time', 0) for op in operations)
            rollback_count = sum(1 for op in operations if op.get('rollback_performed', False))
            
            for op in operations:
                operation_types[op.get('operation_type', 'unknown')] += 1
                channels[op.get('channel', 'unknown')] += 1
            
            # 生成报告
            report = f"""
📊 SureClaw 日报 - {date}
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📈 操作统计:
  • 总操作数: {total_ops}
  • 成功操作: {successful_ops} ({successful_ops/max(total_ops,1)*100:.1f}%)
  • 失败操作: {failed_ops} ({failed_ops/max(total_ops,1)*100:.1f}%)
  • 回滚操作: {rollback_count}
  • 总处理文件: {sum(op.get('files_affected', 0) for op in operations)}个
  • 总文件大小: {file_size_total/1024/1024:.1f}MB
  • 总执行时间: {execution_time_total:.1f}秒

📋 操作类型分布:
"""
            
            for op_type, count in sorted(operation_types.items(), key=lambda x: x[1], reverse=True):
                report += f"  • {op_type}: {count}次 ({count/max(total_ops,1)*100:.1f}%)\n"
            
            if channels:
                report += f"\n📱 渠道分布:\n"
                for channel, count in sorted(channels.items(), key=lambda x: x[1], reverse=True):
                    report += f"  • {channel}: {count}次\n"
            
            # 失败操作详情
            failed_operations = [op for op in operations if not op.get('success', True)]
            if failed_operations:
                report += f"\n❌ 失败操作详情:\n"
                for op in failed_operations[:3]:  # 只显示前3个
                    report += f"  • {op.get('operation_type', 'unknown')}: {op.get('error_message', '未知错误')}\n"
                if len(failed_operations) > 3:
                    report += f"  ... 还有{len(failed_operations) - 3}个失败操作\n"
            
            return report.strip()
            
        except Exception as e:
            return f"Error: 生成日报失败: {str(e)}"
    
    def _get_performance_summary(self) -> str:
        """获取性能摘要"""
        try:
            summary = {
                'total_operations': sum(self.metrics['operation_counts'].values()),
                'operation_breakdown': dict(self.metrics['operation_counts']),
                'average_times': {},
                'error_rates': {},
                'file_size_distribution': dict(self.metrics['file_size_histogram']),
                'current_load': len(self.metrics['active_operations'])
            }
            
            # 计算平均时间
            for op_type, times in self.metrics['operation_times'].items():
                if times:
                    summary['average_times'][op_type] = sum(times) / len(times)
                else:
                    summary['average_times'][op_type] = 0
            
            # 计算错误率
            for op_type, errors in self.metrics['error_rates'].items():
                if errors:
                    summary['error_rates'][op_type] = sum(errors) / len(errors)
                else:
                    summary['error_rates'][op_type] = 0
            
            # 性能告警
            alerts = []
            for op_type, avg_time in summary['average_times'].items():
                if avg_time > 300:  # 5分钟
                    alerts.append(f"{op_type}操作平均耗时过长: {avg_time:.1f}秒")
            
            for op_type, error_rate in summary['error_rates'].items():
                if error_rate > 0.1:  # 10%错误率
                    alerts.append(f"{op_type}操作错误率过高: {error_rate:.1%}")
            
            # 生成报告
            report = f"""
⚡ SureClaw 性能摘要
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📊 总体性能:
  • 总操作数: {summary['total_operations']}
  • 当前活跃操作: {summary['current_load']}

📈 操作性能:
"""
            
            for op_type, avg_time in sorted(summary['average_times'].items(), key=lambda x: x[1], reverse=True)[:5]:
                count = summary['operation_breakdown'].get(op_type, 0)
                error_rate = summary['error_rates'].get(op_type, 0)
                report += f"  • {op_type}: {avg_time:.2f}秒/次 (总计{count}次, 错误率{error_rate:.1%})\n"
            
            # 文件大小分布
            if summary['file_size_distribution']:
                report += f"\n📁 文件大小分布:\n"
                for size_bucket, count in sorted(summary['file_size_distribution'].items()):
                    size_range = f"{size_bucket*10}-{(size_bucket+1)*10}MB" if size_bucket < 9 else "90MB+"
                    report += f"  • {size_range}: {count}次\n"
            
            if alerts:
                report += f"\n🚨 性能告警:\n"
                for alert in alerts:
                    report += f"  ⚠️ {alert}\n"
            
            return report.strip()
            
        except Exception as e:
            return f"Error: 生成性能摘要失败: {str(e)}"
    
    def _cleanup_old_logs(self, max_age_days: int) -> str:
        """清理旧的审计日志"""
        try:
            current_time = time.time()
            max_age_seconds = max_age_days * 24 * 60 * 60
            
            removed_count = 0
            total_size_freed = 0
            
            # 查找所有审计文件
            for audit_file in self.audit_dir.glob("audit_*.jsonl"):
                try:
                    file_age = current_time - audit_file.stat().st_mtime
                    
                    if file_age > max_age_seconds:
                        file_size = audit_file.stat().st_size
                        audit_file.unlink()
                        removed_count += 1
                        total_size_freed += file_size
                        
                except Exception as e:
                    print(f"Warning: 清理审计文件失败 {audit_file}: {e}")
            
            size_mb = total_size_freed / 1024 / 1024
            return f"✅ 清理完成: 删除{removed_count}个审计文件，释放{size_mb:.1f}MB空间"
            
        except Exception as e:
            return f"Error: 清理审计日志失败: {str(e)}"
    
    def _sanitize_parameters(self, parameters: Dict[str, Any]) -> Dict[str, Any]:
        """敏感参数脱敏"""
        sanitized = parameters.copy()
        sensitive_keys = ['password', 'token', 'secret', 'key', 'credential', 'auth']
        
        for key in sanitized:
            if any(sensitive in key.lower() for sensitive in sensitive_keys):
                sanitized[key] = '[REDACTED]'
        
        return sanitized
    
    def _is_high_risk_operation(self, operation_data: Dict[str, Any]) -> bool:
        """判断是否为高风险操作"""
        risk_indicators = [
            operation_data.get('files_affected', 0) > 100,  # 大批量操作
            operation_data.get('file_size_total', 0) > 100 * 1024 * 1024,  # 大文件操作
            operation_data.get('operation_type', '') in ['delete', 'format', 'overwrite'],  # 破坏性操作
            not operation_data.get('validation_passed', True),  # 验证失败
            not operation_data.get('success', True)  # 执行错误
        ]
        
        return any(risk_indicators)
    
    def _is_high_risk_operation_dict(self, entry: Dict[str, Any]) -> bool:
        """判断审计条目是否为高风险操作"""
        return self._is_high_risk_operation(entry)
    
    def _send_alert(self, operation_data: Dict[str, Any], audit_entry: Dict[str, Any]) -> None:
        """发送告警（这里可以集成到消息系统）"""
        alert_message = f"""
🚨 SureClaw 高风险操作告警
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

⚠️ 检测到高风险操作:
  • 操作ID: {audit_entry['operation_id']}
  • 操作类型: {audit_entry['operation_type']}
  • 用户: {audit_entry['user_id']}
  • 渠道: {audit_entry['channel']}
  • 影响文件: {audit_entry['files_affected']}个
  • 文件大小: {audit_entry['file_size_total']/1024/1024:.1f}MB
  • 执行时间: {audit_entry['execution_time']:.1f}秒
  • 验证状态: {'通过' if audit_entry['validation_passed'] else '失败'}
  • 成功状态: {'成功' if audit_entry['success'] else '失败'}
  • 回滚状态: {'已回滚' if audit_entry['rollback_performed'] else '未回滚'}

📍 操作参数:
  {json.dumps(audit_entry['parameters'], ensure_ascii=False, indent=2)[:500]}...

⏰ 时间: {audit_entry['timestamp']}
"""
        
        # 这里可以集成到消息总线，发送到管理员
        print(alert_message)
        
        # 也可以写入专门的告警日志
        alert_file = self.audit_dir / f"alerts_{datetime.now().strftime('%Y-%m-%d')}.log"
        with open(alert_file, 'a', encoding='utf-8') as f:
            f.write(alert_message + '\n')