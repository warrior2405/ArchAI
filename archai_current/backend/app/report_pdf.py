"""
Track B — PDF export, per Ch10.6/10.7's F2 scope ("PDF via WeasyPrint.
Cover page with thumbnails."). Builds one HTML document (cover page +
8 report sections + BOQ summary) and renders it to PDF bytes.

Drawing thumbnails on the cover page are the actual generated SVGs
(Phase 6), scaled down via CSS grid — not placeholder images. WeasyPrint
renders inline SVG natively, so no separate rasterization step is
needed before embedding.
"""
import datetime
import xml.sax.saxutils as xml_escape

import weasyprint

from app.track_b_report import Report
from app.engine.boq import BoqResult

PDF_CSS = """
@page {
    size: A4;
    margin: 2cm 2cm 2.5cm 2cm;
    @bottom-center {
        content: "ArchAI — " counter(page) " / " counter(pages);
        font-size: 8pt;
        color: #888;
        font-family: 'IBM Plex Mono', monospace;
    }
}
body {
    font-family: 'IBM Plex Sans', Arial, sans-serif;
    color: #232323;
    font-size: 10.5pt;
    line-height: 1.55;
}
.cover {
    page-break-after: always;
    text-align: center;
    padding-top: 0.8cm;
}
.cover .brand {
    font-family: 'Space Grotesk', Arial, sans-serif;
    font-size: 24pt;
    font-weight: 700;
    color: #16324F;
    letter-spacing: 0.02em;
}
.cover .subtitle {
    font-size: 12pt;
    color: #2C5478;
    margin-top: 4pt;
    margin-bottom: 18pt;
}
.cover .project-name {
    font-size: 17pt;
    font-weight: 600;
    margin-bottom: 3pt;
}
.cover .project-meta {
    font-size: 9pt;
    color: #666;
    margin-bottom: 14pt;
}
.thumbnail-grid {
    display: flex;
    flex-wrap: wrap;
    justify-content: center;
    gap: 10pt;
    margin-top: 10pt;
}
.thumbnail-grid .thumb {
    width: 44%;
    max-height: 6.8cm;
    overflow: hidden;
    border: 1px solid #D9D3C4;
    padding: 5pt;
}
.thumbnail-grid .thumb svg {
    width: 100%;
    height: auto;
    max-height: 6cm;
}
.thumbnail-grid .thumb .caption {
    font-family: 'IBM Plex Mono', monospace;
    font-size: 8pt;
    color: #888;
    margin-top: 3pt;
}
.cover .disclaimer {
    margin-top: 16pt;
    font-size: 7.5pt;
    color: #999;
    padding: 0 2.5cm;
    line-height: 1.4;
}
.section {
    page-break-inside: avoid;
    margin-bottom: 18pt;
}
.section h2 {
    font-family: 'Space Grotesk', Arial, sans-serif;
    font-size: 13pt;
    color: #16324F;
    border-bottom: 1.5pt solid #16324F;
    padding-bottom: 4pt;
    margin-bottom: 8pt;
}
.section h2 .code {
    font-family: 'IBM Plex Mono', monospace;
    font-size: 9pt;
    color: #D98E2B;
    margin-right: 8pt;
}
.section p { margin: 0 0 8pt 0; }
table.boq {
    width: 100%;
    border-collapse: collapse;
    font-size: 8.5pt;
    margin-top: 6pt;
}
table.boq th {
    text-align: left;
    font-size: 7.5pt;
    text-transform: uppercase;
    color: #777;
    border-bottom: 1pt solid #D9D3C4;
    padding: 4pt 6pt;
}
table.boq td {
    padding: 3.5pt 6pt;
    border-bottom: 0.5pt solid #EFEBE0;
}
table.boq td.num { text-align: right; font-family: 'IBM Plex Mono', monospace; }
table.boq tr.total td {
    border-top: 1.5pt solid #16324F;
    font-weight: 600;
    font-family: 'IBM Plex Mono', monospace;
}
"""


def _esc(s: str) -> str:
    return xml_escape.escape(str(s))


def generate_report_pdf(
    report: Report, svg_files: dict[str, str], boq: BoqResult | None, project_name: str,
) -> bytes:
    today = datetime.date.today().strftime("%d %B %Y")

    thumbnails_html = "".join(
        f'<div class="thumb">{svg}<div class="caption">{_esc(code)}</div></div>'
        for code, svg in svg_files.items()
    )

    sections_html = "".join(
        f'<div class="section"><h2><span class="code">{_esc(s.code)}</span>{_esc(s.title)}</h2>'
        + "".join(f"<p>{_esc(p)}</p>" for p in s.body.split("\n\n"))
        + "</div>"
        for s in report.sections
    )

    boq_html = ""
    if boq is not None and boq.items:
        rows = "".join(
            f'<tr><td>{_esc(i.description)}</td><td class="num">{i.quantity:,.2f}</td>'
            f'<td>{_esc(i.unit)}</td><td class="num">{i.rate_inr:,.0f}</td>'
            f'<td class="num">{i.amount_inr:,.0f}</td></tr>'
            for i in boq.items
        )
        boq_html = f"""
        <div class="section">
          <h2><span class="code">BOQ</span>Structural Bill of Quantities</h2>
          <table class="boq">
            <thead><tr><th>Item</th><th class="num">Qty</th><th>Unit</th>
              <th class="num">Rate (Rs.)</th><th class="num">Amount (Rs.)</th></tr></thead>
            <tbody>{rows}
              <tr class="total"><td colspan="4">TOTAL ESTIMATE</td>
                <td class="num">Rs. {boq.total_estimate_inr:,.0f}</td></tr>
            </tbody>
          </table>
          <p style="font-size:8pt;color:#999;margin-top:6pt;">
            Illustrative Ahmedabad-market rates — not verified current Schedule of Rates figures.
          </p>
        </div>"""

    html_doc = f"""<!DOCTYPE html>
<html><head><meta charset="utf-8"></head><body>
<div class="cover">
  <div class="brand">ArchAI</div>
  <div class="subtitle">AI Design Summary Report</div>
  <div class="project-name">{_esc(project_name)}</div>
  <div class="project-meta">Ahmedabad &middot; {_esc(today)}</div>
  <div class="thumbnail-grid">{thumbnails_html}</div>
  <div class="disclaimer">
    ArchAI is not a licensed architectural firm. This report and the accompanying drawings
    are engineering-informed but are not a substitute for drawings prepared, reviewed, and
    stamped by a licensed architect or structural engineer. This is an academic project and
    is not intended for construction use.
  </div>
</div>
{sections_html}
{boq_html}
</body></html>"""

    return weasyprint.HTML(string=html_doc).write_pdf(stylesheets=[weasyprint.CSS(string=PDF_CSS)])
