"""
Tests for report_pdf.py. Includes a regression test for a real layout
bug: the cover page's disclaimer text originally overflowed onto an
otherwise-blank second page because the cover's padding/spacing didn't
fit one A4 page alongside the 4 drawing thumbnails — caught by
actually rendering the PDF to images and looking at it, not by
checking byte output alone.
"""
import subprocess
import shutil

import pytest

from app.engine.pipeline import run_track_a_pipeline
from app.track_b_report import generate_report
from app.report_pdf import generate_report_pdf
from scripts.seed_golden_project import GOLDEN_PROJECT_UPP
from scripts.seed_boq_rates import RATES


def _golden_pdf():
    result = run_track_a_pipeline(
        upp=GOLDEN_PROJECT_UPP, city="Ahmedabad", front_setback_m=3.0,
        rear_setback_m=1.5, side_setback_m=1.5, fsi_base=1.8, seismic_zone="III",
        boq_rates=RATES,
    )
    report = generate_report(
        upp=GOLDEN_PROJECT_UPP, city="Ahmedabad", jurisdiction="AUDA", seismic_zone="III",
        front_setback_m=3.0, side_setback_m=1.5, rear_setback_m=1.5,
        pipeline_result=result, drawing_codes=list(result.svg_files.keys()), client=None,
    )
    pdf_bytes = generate_report_pdf(report, result.svg_files, result.boq, "Raju's 3BHK")
    return pdf_bytes


def test_pdf_has_valid_magic_bytes():
    pdf_bytes = _golden_pdf()
    assert pdf_bytes[:4] == b"%PDF"


def test_pdf_is_reasonably_sized():
    """Not empty, not absurdly bloated (would suggest broken SVG
    embedding duplicating content)."""
    pdf_bytes = _golden_pdf()
    assert 10_000 < len(pdf_bytes) < 2_000_000


@pytest.mark.skipif(shutil.which("pdfinfo") is None, reason="poppler-utils not installed")
def test_cover_page_disclaimer_does_not_overflow_to_its_own_page():
    """Regression test for the real layout bug: an earlier version of
    the cover page's CSS produced a 7-page PDF where page 2 was almost
    entirely blank except for the disclaimer paragraph that didn't fit
    on page 1. After the fix, the whole cover (branding, project info,
    4 thumbnails, disclaimer) fits on page 1 — verified here by
    checking total page count dropped to the expected 6 (1 cover + 4
    report sections worth of content + 1 BOQ page), not 7."""
    pdf_bytes = _golden_pdf()
    with open("/tmp/_test_report.pdf", "wb") as f:
        f.write(pdf_bytes)
    result = subprocess.run(["pdfinfo", "/tmp/_test_report.pdf"], capture_output=True, text=True)
    pages_line = next(l for l in result.stdout.splitlines() if l.startswith("Pages:"))
    page_count = int(pages_line.split(":")[1].strip())
    assert page_count <= 6, f"expected cover disclaimer to fit on page 1, got {page_count} pages"
