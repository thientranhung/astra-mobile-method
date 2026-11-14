"""Tìm thư mục làm việc của kho kiến thức (nơi có brief.yaml, batches/, cây key).

Thứ tự: biến ASTRA_KNOWLEDGE_ROOT, rồi ./knowledge/ai-search, ./ai-search, rồi thư mục hiện tại.
Các script nằm trong plugin; dữ liệu nằm ở repo của người giữ kho, không bao giờ trong thư mục plugin
(bản cập nhật plugin ghi đè thư mục plugin).
"""
import os
import sys
from pathlib import Path


def knowledge_root() -> Path:
    env = os.environ.get("ASTRA_KNOWLEDGE_ROOT")
    cands = [Path(env)] if env else [Path("knowledge/ai-search"), Path("ai-search"), Path(".")]
    for c in cands:
        if (c / "brief.yaml").is_file():
            return c.resolve()
    sys.exit("không thấy brief.yaml: chạy ở gốc repo kho kiến thức, hoặc đặt ASTRA_KNOWLEDGE_ROOT")
