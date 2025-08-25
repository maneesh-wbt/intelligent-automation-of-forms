from __future__ import annotations
import typer, json, pathlib
from rich import print
from . import pdf_utils
from .filler import load_profile, fill_pdf
from .reporter import summarize


app = typer.Typer(add_completion=False, help="Provider Form Auto-Filler CLI")


@app.command()
def analyze_form(pdf: str, out: str = typer.Option(..., "--out", help="Path to save grid-overlay PDF")):
    fields = pdf_utils.list_acroform_fields(pdf)
    print({"acroform_fields": fields})
    pdf_utils.draw_grid(pdf, out)
    print(f"[green]Wrote grid overlay to[/green] {out}")


@app.command()
def fill_pdf_cmd(
pdf: str = typer.Option(..., "--pdf", help="Input PDF path"),
data: str = typer.Option(..., "--data", help="Provider JSON path"),
mapping: str = typer.Option(..., "--mapping", help="YAML mapping"),
out: str = typer.Option(..., "--out", help="Output PDF path"),
audit_out: str = typer.Option("output/audit.json", "--audit-out", help="Write audit JSON here"),
):
    prof = load_profile(data)
    used_acro, n_overlays, audit = fill_pdf(pdf, out, prof, mapping, audit_out)
    print({"used_acroform": used_acro, "overlay_count": n_overlays, "output_pdf": out, "audit_json": audit_out})
    s = summarize(audit)
    print({"summary": {k: v for k, v in s.items() if not isinstance(v, list)}})
    with open("output/summary.json", "w") as f:
        json.dump(s, f, indent=2)
    print("[green]Wrote summary to output/summary.json[/green]")


@app.command()
def report(last: bool = typer.Option(True, "--last/--no-last", help="Show last summary from output/summary.json")):
    if last:
        p = pathlib.Path("output/summary.json")
    if p.exists():
        print(json.loads(p.read_text()))
    else:
        print("[yellow]No summary found.[/yellow]")


if __name__ == "__main__":
    app()