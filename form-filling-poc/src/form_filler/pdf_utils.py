from __future__ import annotations
from typing import List, Tuple, Optional, Dict, Any
import fitz # PyMuPDF
from pypdf import PdfReader, PdfWriter


def list_acroform_fields(pdf_path: str) -> List[str]:
    try:
        reader = PdfReader(pdf_path)
        fields = reader.get_fields()
        if not fields:
            return []
        return list(fields.keys())
    except Exception:
        return []


def write_acroform(pdf_path: str, out_path: str, values: Dict[str, Any]) -> bool:
    try:
        reader = PdfReader(pdf_path)
        writer = PdfWriter()
        writer.clone_document_from_reader(reader)
        writer.update_page_form_field_values(writer.pages, values)
        with open(out_path, 'wb') as f:
            writer.write(f)
        return True
    except Exception:
        return False


def draw_grid(pdf_path: str, out_path: str, step: float = 0.05) -> None:
    doc = fitz.open(pdf_path)
    for page in doc:
        w, h = page.rect.width, page.rect.height
        # vertical lines
        x = 0.0
        while x <= 1.0:
            page.draw_line((x*w, 0), (x*w, h), color=(0,0,0), width=0.3)
            page.insert_text((x*w+2, 10), f"x={x:.2f}", fontsize=6)
            x += step
        # horizontal lines
        y = 0.0
        while y <= 1.0:
            page.draw_line((0, y*h), (w, y*h), color=(0,0,0), width=0.3)
            page.insert_text((2, y*h+8), f"y={y:.2f}", fontsize=6)
            y += step
    doc.save(out_path)


def overlay_text(pdf_path: str, out_path: str, overlays: List[Tuple[int, float, float, str, float]]):
    """overlays: list of (page_index 1-based, x_frac, y_frac, text, font_size)"""
    doc = fitz.open(pdf_path)
    for page_idx, x, y, text, fs in overlays:
        p = doc[page_idx-1]
        w, h = p.rect.width, p.rect.height
        p.insert_text((x*w, y*h), text, fontsize=fs, color=(0,0,0))
    doc.save(out_path)