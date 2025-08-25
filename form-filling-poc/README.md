# Provider Form Auto-Filler (POC)


A Python CLI that reads a provider JSON profile and fills static/AcroForm PDFs.
Designed for **VS Code** with a clean, extensible architecture and **human-in-the-loop** review.


## Highlights
- Deterministic mapping with **confidence scores** and missing-field flags
- Works with **AcroForm** PDFs when fields exist; otherwise overlays text via **PyMuPDF**
- Extensible **YAML mapping** (JSONPath-like keys) per form
- CLI via **Typer** with subcommands: `analyze-form`, `fill-pdf`, `report`
- Example data and form included (Texas LHL234) from the client POC


## Quickstart
```bash
python -m venv .venv && . .venv/bin/activate # Windows: .venv\\Scripts\\activate
pip install -r requirements.txt


# Analyze a PDF (lists fields and writes a grid overlay PDF for coordinate calibration)
python -m form_filler.cli analyze-form samples/TexasApplication.pdf --out output/texas_grid.pdf


# Fill the Texas application using the sample provider JSON and YAML mapping
python -m form_filler.cli fill-pdf \
--pdf samples/TexasApplication.pdf \
--data samples/provider_data_amit_om.json \
--mapping configs/texas_lhl234.yaml \
--out output/texas_filled.pdf


# Generate a summary report (also written during fill)
python -m form_filler.cli report --last