"""Absolute paths of the folders of the project."""

from pathlib import Path


SRC_DIR = Path(__file__).resolve().parent   # the "src" folder
PROJECT_DIR = SRC_DIR.parent                # where config.json lives