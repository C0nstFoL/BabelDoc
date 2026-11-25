"""Stable project data paths."""

from pathlib import Path

# 配置文件路径（放在项目目录下，避免 macOS 沙箱权限问题）
CONFIG_DIR = Path(__file__).resolve().parent.parent
CONFIG_FILE = CONFIG_DIR / ".babeldoc_config.json"
