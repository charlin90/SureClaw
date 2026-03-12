#!/usr/bin/env python3
"""
SureClaw nanobot同步管理器
自动化管理nanobot源代码包含和更新
"""

import os
import shutil
import subprocess
import json
import argparse
from datetime import datetime
from pathlib import Path

class Colors:
    HEADER = '\033[95m'
    OKBLUE = '\033[94m'
    OKCYAN = '\033[96m'
    OKGREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'

class NanobotSyncManager:
    def __init__(self, config_file="sync_config.json"):
        self.config = self.load_config(config_file)
        self.timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        self.project_root = Path.cwd()
        
    def print_header(self, text):
        print(f"\n{Colors.HEADER}{Colors.BOLD}{'='*60}{Colors.ENDC}")
        print(f"{Colors.HEADER}{Colors.BOLD}{text.center(60)}{Colors.ENDC}")
        print(f"{Colors.HEADER}{Colors.BOLD}{'='*60}{Colors.ENDC}\n")
    
    def print_success(self, text):
        print(f"{Colors.OKGREEN}✅ {text}{Colors.ENDC}")
    
    def print_warning(self, text):
        print(f"{Colors.WARNING}⚠️  {text}{Colors.ENDC}")
    
    def print_error(self, text):
        print(f"{Colors.FAIL}❌ {text}{Colors.ENDC}")
    
    def print_info(self, text):
        print(f"{Colors.OKBLUE}ℹ️  {text}{Colors.ENDC}")
    
    def load_config(self, config_file):
        """加载同步配置"""
        default_config = {
            "nanobot_repo": "https://github.com/ai16z/nanobot",
            "local_original": "src/nanobot_original",
            "local_custom": "src/nanobot_custom", 
            "patches_dir": "patches",
            "backup_dir": "backups",
            "vendor_dir": "vendor",
            "auto_apply_patches": True,
            "conflict_resolution": "manual",  # manual, ours, theirs
            "create_vendor_copy": True,
            "track_modifications": True
        }
        
        config_path = self.project_root / config_file
        if config_path.exists():
            try:
                with open(config_path, 'r') as f:
                    loaded_config = json.load(f)
                    merged_config = {**default_config, **loaded_config}
                    self.print_success(f"加载配置文件: {config_file}")
                    return merged_config
            except Exception as e:
                self.print_error(f"配置文件加载失败: {e}")
                self.print_info("使用默认配置")
                return default_config
        
        self.print_info("使用默认配置")
        return default_config
    
    def save_config(self, config_file="sync_config.json"):
        """保存配置到文件"""
        config_path = self.project_root / config_file
        try:
            with open(config_path, 'w') as f:
                json.dump(self.config, f, indent=2)
            self.print_success(f"配置已保存到: {config_file}")
        except Exception as e:
            self.print_error(f"配置保存失败: {e}")
    
    def check_environment(self):
        """检查运行环境"""
        self.print_info("检查运行环境...")
        
        # 检查Git
        try:
            result = subprocess.run(["git", "--version"], 
                                  capture_output=True, text=True, check=True)
            git_version = result.stdout.strip()
            self.print_success(f"Git版本: {git_version}")
        except (subprocess.CalledProcessError, FileNotFoundError):
            self.print_error("未安装Git，请先安装Git")
            return False
        
        # 检查Python
        python_version = f"{os.sys.version_info.major}.{os.sys.version_info.minor}.{os.sys.version_info.micro}"
        self.print_success(f"Python版本: {python_version}")
        
        # 检查项目结构
        required_dirs = ['src', 'tests', 'docs']
        for dir_name in required_dirs:
            dir_path = self.project_root / dir_name
            if not dir_path.exists():
                self.print_warning(f"目录不存在，创建: {dir_name}")
                dir_path.mkdir(parents=True, exist_ok=True)
        
        return True
    
    def create_directory_structure(self):
        """创建必要的目录结构"""
        self.print_info("创建目录结构...")
        
        dirs_to_create = [
            self.config['local_original'],
            self.config['local_custom'],
            self.config['patches_dir'],
            self.config['backup_dir'],
            self.config['vendor_dir'],
            f"{self.config['patches_dir']}/modifications",
            f"{self.config['patches_dir']}/auto_generated",
            "scripts",
            "docs/vendor"
        ]
        
        for dir_path in dirs_to_create:
            full_path = self.project_root / dir_path
            full_path.mkdir(parents=True, exist_ok=True)
            self.print_info(f"创建目录: {dir_path}")
        
        self.print_success("目录结构创建完成")
    
    def backup_current(self):
        """备份当前版本"""
        backup_path = self.project_root / f"{self.config['backup_dir']}/nanobot_backup_{self.timestamp}"
        self.print_info(f"备份当前版本到: {backup_path}")
        
        custom_path = self.project_root / self.config['local_custom']
        if custom_path.exists():
            shutil.copytree(custom_path, backup_path)
            self.print_success(f"备份完成: {backup_path.name}")
            
            # 创建备份信息文件
            info_file = backup_path / "backup_info.json"
            backup_info = {
                "timestamp": self.timestamp,
                "created_at": datetime.now().isoformat(),
                "source": str(custom_path),
                "backup_type": "manual_backup"
            }
            
            with open(info_file, 'w') as f:
                json.dump(backup_info, f, indent=2)
            
            return backup_path
        else:
            self.print_warning(f"未找到当前版本，跳过备份: {custom_path}")
            return None
    
    def fetch_latest(self):
        """获取最新nanobot代码"""
        self.print_info("获取最新nanobot代码...")
        
        temp_dir = self.project_root / f"temp_nanobot_{self.timestamp}"
        
        try:
            # 克隆最新代码
            self.print_info(f"克隆仓库: {self.config['nanobot_repo']}")
            result = subprocess.run([
                "git", "clone", 
                self.config['nanobot_repo'], 
                str(temp_dir),
                "--depth", "1"
            ], check=True, capture_output=True, text=True)
            
            # 获取版本信息
            result = subprocess.run(
                ["git", "-C", str(temp_dir), "rev-parse", "HEAD"],
                capture_output=True, text=True, check=True
            )
            commit_hash = result.stdout.strip()[:8]
            
            # 获取版本标签（如果有）
            try:
                result = subprocess.run(
                    ["git", "-C", str(temp_dir), "describe", "--tags", "--exact-match"],
                    capture_output=True, text=True
                )
                if result.returncode == 0:
                    version_tag = result.stdout.strip()
                    self.print_success(f"获取完成，版本: {version_tag} ({commit_hash})")
                else:
                    self.print_success(f"获取完成，提交: {commit_hash}")
            except:
                self.print_success(f"获取完成，提交: {commit_hash}")
            
            return temp_dir, commit_hash
            
        except subprocess.CalledProcessError as e:
            self.print_error(f"获取失败: {e}")
            if e.stderr:
                self.print_error(f"错误信息: {e.stderr}")
            return None, None
        except Exception as e:
            self.print_error(f"获取异常: {e}")
            return None, None
    
    def compare_versions(self, old_path, new_path):
        """比较版本差异"""
        self.print_info("比较版本差异...")
        
        changes = {
            "added": [],
            "modified": [],
            "deleted": [],
            "renamed": [],
            "total_files": 0
        }
        
        try:
            # 使用git diff进行详细比较
            result = subprocess.run([
                "git", "diff", "--name-status", 
                str(old_path), str(new_path)
            ], capture_output=True, text=True)
            
            if result.returncode != 0:
                # 如果git diff失败，使用文件系统比较
                self.print_warning("git diff失败，使用文件系统比较")
                return self.compare_filesystem(old_path, new_path)
            
            for line in result.stdout.strip().split('\n'):
                if not line:
                    continue
                    
                parts = line.split('\t')
                status = parts[0]
                
                if status.startswith('A'):
                    changes["added"].append(parts[1])
                elif status.startswith('M'):
                    changes["modified"].append(parts[1])
                elif status.startswith('D'):
                    changes["deleted"].append(parts[1])
                elif status.startswith('R'):
                    if len(parts) >= 3:
                        changes["renamed"].append({
                            "old": parts[1],
                            "new": parts[2]
                        })
            
            changes["total_files"] = (
                len(changes["added"]) + 
                len(changes["modified"]) + 
                len(changes["deleted"]) + 
                len(changes["renamed"])
            )
            
            self.print_success(f"差异分析完成:")
            self.print_info(f"   新增: {len(changes['added'])} 个文件")
            self.print_info(f"   修改: {len(changes['modified'])} 个文件") 
            self.print_info(f"   删除: {len(changes['deleted'])} 个文件")
            self.print_info(f"   重命名: {len(changes['renamed'])} 个文件")
            self.print_info(f"   总计: {changes['total_files']} 个变更")
            
        except Exception as e:
            self.print_error(f"差异分析失败: {e}")
            return changes
        
        return changes
    
    def compare_filesystem(self, old_path, new_path):
        """文件系统级别的比较"""
        changes = {
            "added": [],
            "modified": [],
            "deleted": [],
            "total_files": 0
        }
        
        old_files = set()
        new_files = set()
        
        # 收集旧版本文件
        if old_path.exists():
            for root, dirs, files in os.walk(old_path):
                for file in files:
                    rel_path = os.path.relpath(os.path.join(root, file), old_path)
                    old_files.add(rel_path)
        
        # 收集新版本文件
        if new_path.exists():
            for root, dirs, files in os.walk(new_path):
                for file in files:
                    rel_path = os.path.relpath(os.path.join(root, file), new_path)
                    new_files.add(rel_path)
        
        # 分析差异
        changes["added"] = list(new_files - old_files)
        changes["deleted"] = list(old_files - new_files)
        
        # 检查修改的文件
        common_files = old_files & new_files
        for file_path in common_files:
            old_file = old_path / file_path
            new_file = new_path / file_path
            
            if old_file.exists() and new_file.exists():
                # 比较文件内容
                try:
                    with open(old_file, 'rb') as f1, open(new_file, 'rb') as f2:
                        if f1.read() != f2.read():
                            changes["modified"].append(file_path)
                except:
                    changes["modified"].append(file_path)
        
        changes["total_files"] = (
            len(changes["added"]) + 
            len(changes["modified"]) + 
            len(changes["deleted"])
        )
        
        return changes
    
    def create_vendor_copy(self, source_path, version_info):
        """创建vendor副本"""
        if not self.config['create_vendor_copy']:
            return
        
        vendor_dir = self.project_root / self.config['vendor_dir']
        vendor_subdir = vendor_dir / f"nanobot_{version_info['commit'][:8]}"
        
        self.print_info(f"创建vendor副本: {vendor_subdir}")
        
        try:
            shutil.copytree(source_path, vendor_subdir)
            
            # 创建vendor信息文件
            vendor_info = {
                "source": self.config['nanobot_repo'],
                "commit": version_info['commit'],
                "timestamp": version_info['timestamp'],
                "copied_at": datetime.now().isoformat(),
                "purpose": "vendor_copy_for_reference"
            }
            
            info_file = vendor_subdir / "vendor_info.json"
            with open(info_file, 'w') as f:
                json.dump(vendor_info, f, indent=2)
            
            self.print_success(f"Vendor副本创建完成: {vendor_subdir.name}")
            
        except Exception as e:
            self.print_error(f"Vendor副本创建失败: {e}")
    
    def generate_modification_report(self, changes, version_info):
        """生成修改报告"""
        if not self.config['track_modifications']:
            return
        
        report_file = self.project_root / f"{self.config['patches_dir']}/modifications/sync_report_{self.timestamp}.md"
        
        self.print_info(f"生成修改报告: {report_file}")
        
        report_content = f"""# SureClaw nanobot同步报告

**同步时间**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
**nanobot版本**: {version_info.get('commit', 'unknown')[:8]}
**同步类型**: 上游代码同步

## 📊 变更统计

- **新增文件**: {len(changes['added'])}
- **修改文件**: {len(changes['modified'])}
- **删除文件**: {len(changes['deleted'])}
- **重命名文件**: {len(changes.get('renamed', []))}
- **总计变更**: {changes['total_files']}

## 📋 详细变更

### 🆕 新增文件
"""
        
        if changes['added']:
            for file in changes['added']:
                report_content += f"- `{file}`\n"
        else:
            report_content += "*无新增文件*\n"
        
        report_content += "\n### ✏️ 修改文件\n"
        if changes['modified']:
            for file in changes['modified']:
                report_content += f"- `{file}`\n"
        else:
            report_content += "*无修改文件*\n"
        
        report_content += "\n### 🗑️ 删除文件\n"
        if changes['deleted']:
            for file in changes['deleted']:
                report_content += f"- `{file}`\n"
        else:
            report_content += "*无删除文件*\n"
        
        if changes.get('renamed'):
            report_content += "\n### 🔄 重命名文件\n"
            for rename in changes['renamed']:
                report_content += f"- `{rename['old']}` → `{rename['new']}`\n"
        
        report_content += f"""

## 🔧 后续操作

1. **检查关键文件**: 重点关注修改的核心文件
2. **验证兼容性**: 确保SureClaw功能正常
3. **更新文档**: 如有必要，更新相关文档
4. **测试部署**: 在测试环境验证所有功能

## 📞 支持

如有问题，请联系维护团队或提交Issue。

---
*此报告由SureClaw同步管理器自动生成*
"""
        
        try:
            with open(report_file, 'w', encoding='utf-8') as f:
                f.write(report_content)
            self.print_success(f"修改报告生成完成: {report_file.name}")
        except Exception as e:
            self.print_error(f"报告生成失败: {e}")
    
    def sync(self, generate_patches=False, create_backup=True):
        """执行完整同步流程"""
        self.print_header("SureClaw nanobot同步管理器")
        
        # 1. 环境检查
        if not self.check_environment():
            return False
        
        # 2. 创建目录结构
        self.create_directory_structure()
        
        # 3. 备份当前版本（可选）
        if create_backup:
            backup_path = self.backup_current()
        
        # 4. 获取最新代码
        temp_dir, commit_hash = self.fetch_latest()
        if not temp_dir:
            return False
        
        version_info = {
            "commit": commit_hash,
            "timestamp": self.timestamp
        }
        
        # 5. 比较版本差异
        original_path = self.project_root / self.config['local_original']
        changes = self.compare_versions(original_path, temp_dir)
        
        # 6. 更新原始版本
        if original_path.exists():
            shutil.rmtree(original_path)
        shutil.copytree(temp_dir, original_path)
        self.print_success("原始版本已更新")
        
        # 7. 创建vendor副本
        self.create_vendor_copy(temp_dir, version_info)
        
        # 8. 生成修改报告
        self.generate_modification_report(changes, version_info)
        
        # 9. 处理自定义版本
        custom_path = self.project_root / self.config['local_custom']
        if custom_path.exists():
            self.print_info("检测到自定义版本，需要手动合并变更")
            self.print_info(f"请参考: {self.config['patches_dir']}/modifications/")
            self.print_info("使用以下命令查看差异:")
            self.print_info(f"git diff {original_path} {custom_path}")
        else:
            # 首次同步，创建自定义版本副本
            self.print_info("首次同步，创建自定义版本副本")
            shutil.copytree(temp_dir, custom_path)
            self.print_success("自定义版本副本创建完成")
        
        # 10. 清理临时文件
        shutil.rmtree(temp_dir)
        
        # 11. 生成补丁（如果请求）
        if generate_patches and custom_path.exists():
            self.generate_patch(original_path, custom_path, "sureclaw_customizations")
        
        self.print_success("同步流程完成")
        self.print_info("后续步骤:")
        self.print_info("1. 检查关键文件的兼容性")
        self.print_info("2. 测试SureClaw功能")
        self.print_info("3. 如有必要，更新自定义版本")
        
        return True
    
    def generate_patch(self, old_path, new_path, patch_name):
        """生成补丁文件"""
        patch_file = self.project_root / f"{self.config['patches_dir']}/auto_generated/{patch_name}_{self.timestamp}.patch"
        
        self.print_info(f"生成补丁: {patch_file}")
        
        try:
            # 确保目录存在
            patch_file.parent.mkdir(parents=True, exist_ok=True)
            
            # 生成补丁内容
            result = subprocess.run([
                "git", "diff", "--no-index", 
                str(old_path), str(new_path)
            ], capture_output=True, text=True)
            
            if result.returncode == 0:
                self.print_info("无差异，跳过补丁生成")
                return
            
            # 写入补丁文件
            with open(patch_file, 'w', encoding='utf-8') as f:
                f.write(result.stdout)
            
            self.print_success(f"补丁生成完成: {patch_file.name}")
            self.print_info(f"补丁大小: {len(result.stdout)} 字符")
            
        except Exception as e:
            self.print_error(f"补丁生成失败: {e}")
    
    def list_backups(self):
        """列出所有备份"""
        backup_dir = self.project_root / self.config['backup_dir']
        if not backup_dir.exists():
            self.print_warning("备份目录不存在")
            return
        
        self.print_header("可用备份列表")
        
        backups = []
        for item in backup_dir.iterdir():
            if item.is_dir() and item.name.startswith("nanobot_backup_"):
                # 检查备份信息文件
                info_file = item / "backup_info.json"
                if info_file.exists():
                    try:
                        with open(info_file, 'r') as f:
                            info = json.load(f)
                        backups.append({
                            "name": item.name,
                            "path": item,
                            "created_at": info.get('created_at', 'unknown'),
                            "size": sum(f.stat().st_size for f in item.rglob('*') if f.is_file())
                        })
                    except:
                        backups.append({
                            "name": item.name,
                            "path": item,
                            "created_at": 'unknown',
                            "size": sum(f.stat().st_size for f in item.rglob('*') if f.is_file())
                        })
        
        if not backups:
            self.print_info("没有找到备份")
            return
        
        # 按时间排序
        backups.sort(key=lambda x: x['created_at'], reverse=True)
        
        self.print_info(f"找到 {len(backups)} 个备份:")
        for i, backup in enumerate(backups, 1):
            size_mb = backup['size'] / (1024 * 1024)
            self.print_info(f"{i}. {backup['name']}")
            self.print_info(f"   创建时间: {backup['created_at']}")
            self.print_info(f"   大小: {size_mb:.1f} MB")
            self.print_info("")
    
    def restore_backup(self, backup_name):
        """恢复备份"""
        backup_dir = self.project_root / self.config['backup_dir']
        backup_path = backup_dir / backup_name
        
        if not backup_path.exists():
            self.print_error(f"备份不存在: {backup_name}")
            return False
        
        self.print_info(f"恢复备份: {backup_name}")
        
        # 备份当前状态
        current_backup = self.backup_current()
        
        # 恢复指定备份
        custom_path = self.project_root / self.config['local_custom']
        if custom_path.exists():
            shutil.rmtree(custom_path)
        
        shutil.copytree(backup_path, custom_path)
        
        self.print_success(f"备份恢复完成: {backup_name}")
        return True

def main():
    """命令行接口"""
    parser = argparse.ArgumentParser(
        description='SureClaw nanobot同步管理器 - 企业级源代码管理',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例:
  # 完整同步流程
  python sync_nanobot.py --sync
  
  # 仅备份当前版本
  python sync_nanobot.py --backup
  
  # 列出所有备份
  python sync_nanobot.py --list-backups
  
  # 恢复指定备份
  python sync_nanobot.py --restore nanobot_backup_20240115_143022
  
  # 生成补丁文件
  python sync_nanobot.py --patch
        """
    )
    
    parser.add_argument('--sync', action='store_true', 
                       help='执行完整同步流程')
    parser.add_argument('--backup', action='store_true', 
                       help='备份当前版本')
    parser.add_argument('--patch', action='store_true', 
                       help='生成补丁文件')
    parser.add_argument('--list-backups', action='store_true', 
                       help='列出所有备份')
    parser.add_argument('--restore', metavar='BACKUP_NAME', 
                       help='恢复指定备份')
    parser.add_argument('--config', default='sync_config.json', 
                       help='配置文件路径 (默认: sync_config.json)')
    parser.add_argument('--no-backup', action='store_true', 
                       help='同步时不创建备份')
    parser.add_argument('--init', action='store_true', 
                       help='初始化项目结构')
    
    args = parser.parse_args()
    
    manager = NanobotSyncManager(args.config)
    
    if args.init:
        manager.create_directory_structure()
        manager.save_config()
        return
    
    if args.sync:
        manager.sync(
            generate_patches=args.patch,
            create_backup=not args.no_backup
        )
    elif args.backup:
        manager.backup_current()
    elif args.patch:
        original_path = manager.project_root / manager.config['local_original']
        custom_path = manager.project_root / manager.config['local_custom']
        if original_path.exists() and custom_path.exists():
            manager.generate_patch(original_path, custom_path, "manual_patch")
        else:
            manager.print_error("需要同时存在原始版本和自定义版本才能生成补丁")
    elif args.list_backups:
        manager.list_backups()
    elif args.restore:
        manager.restore_backup(args.restore)
    else:
        parser.print_help()

if __name__ == "__main__":
    main()