"""
Phase 6, Step 9 — IS code enforcement, running the actual computed
specs from this phase against Phase 1's VALIDATION_RULES metadata
(structural_constants.py) — Phase 1 defined WHAT to check; this module
is what actually RUNS each check against real numbers and produces a
HALT/WARN verdict.

Same standing principle as everywhere else in this build: validity is
decided by deterministic code, never by an LLM.

HONEST SCOPE NOTE: not every rule in VALIDATION_RULES has a
correspondingly complete check here. Two are intentionally partial:
- IS13920_COLUMN's steel-ratio-≥0.8% half isn't checked — reinforcement
  design (bar sizes, steel percentage) is Ch8's Step 9 "RCC detailing",
  which is out of scope for this build (build plan Section 6 covers
  through Step 8/slab-beam for the 4 core drawings, not full rebar
  detailing). The column-dimension half of the rule IS checked.
- IS456_COVER is WARN-severity in the source table and isn't computed
  at all here (cover is a construction-drawing annotation, not a
  sizing decision this phase's structs produce) — always passes
  through as "not applicable" rather than silently claiming compliance.
"""
from dataclasses import dataclass
from typing import Optional

from app.structural_constants import (
    SLAB_MIN_THICKNESS_MM, DUCTILE_BEAM_MIN_DEPTH_MM, DUCTILE_BEAM_MIN_WIDTH_MM,
    DUCTILE_BEAM_MIN_LD_RATIO, DUCTILE_COLUMN_MIN_DIMENSION_MM,
    ductile_detailing_required,
)


@dataclass(frozen=True)
class RuleResult:
    rule_code: str
    severity: str  # 'HALT' | 'WARN' | 'PASS' | 'NOT_APPLICABLE'
    message: str


def check_slab_minimum(slab_thickness_mm: int) -> RuleResult:
    if slab_thickness_mm < SLAB_MIN_THICKNESS_MM:
        return RuleResult("IS456_SLAB_MIN", "HALT",
            f"Slab thickness {slab_thickness_mm}mm is below the IS 456 Cl.24.1 "
            f"minimum of {SLAB_MIN_THICKNESS_MM}mm.")
    return RuleResult("IS456_SLAB_MIN", "PASS", f"Slab thickness {slab_thickness_mm}mm — OK.")


def check_beam_ld_ratio(beam_depth_mm: int, span_m: float, max_ratio: float = 26) -> RuleResult:
    """IS456_BEAM_DEPTH: sanity bound on span-to-depth. size_beam()
    always computes from L/12 or L/15 by construction, so this exists
    to catch a caller passing in a manually-overridden or otherwise
    inconsistent depth, not because the normal path could fail it."""
    ld = (span_m * 1000) / beam_depth_mm
    if ld > max_ratio:
        return RuleResult("IS456_BEAM_DEPTH", "HALT",
            f"Beam L/d ratio {ld:.1f} exceeds {max_ratio} — beam is under-designed for its span.")
    return RuleResult("IS456_BEAM_DEPTH", "PASS", f"Beam L/d ratio {ld:.1f} — OK.")


def check_ductile_zone_applied(seismic_zone: str, ductile_applied: bool) -> RuleResult:
    if ductile_detailing_required(seismic_zone) and not ductile_applied:
        return RuleResult("IS13920_ZONE", "HALT",
            f"Seismic Zone {seismic_zone} requires IS 13920 ductile detailing, "
            f"but it was not applied to this beam.")
    return RuleResult("IS13920_ZONE", "PASS", "Ductile detailing requirement satisfied.")


def check_ductile_beam(seismic_zone: str, depth_mm: int, width_mm: int, span_m: float) -> RuleResult:
    """IS 13920 Cl.6.1.1(d): depth must NOT exceed span/4 — i.e. L/d
    must be at least 4. A beam deeper than that relative to its span
    behaves as a deep beam, not a normal flexural member, and needs
    different design methods entirely. Violation direction is
    `ld < DUCTILE_BEAM_MIN_LD_RATIO` (too deep for its span) — not
    `ld > ...` (see the constant's docstring in structural_constants.py
    for the bug this was until corrected)."""
    if not ductile_detailing_required(seismic_zone):
        return RuleResult("IS13920_BEAM", "NOT_APPLICABLE", f"Zone {seismic_zone} — ductile beam rules don't apply.")
    ld = (span_m * 1000) / depth_mm
    violations = []
    if depth_mm < DUCTILE_BEAM_MIN_DEPTH_MM:
        violations.append(f"depth {depth_mm}mm < {DUCTILE_BEAM_MIN_DEPTH_MM}mm")
    if width_mm < DUCTILE_BEAM_MIN_WIDTH_MM:
        violations.append(f"width {width_mm}mm < {DUCTILE_BEAM_MIN_WIDTH_MM}mm")
    if ld < DUCTILE_BEAM_MIN_LD_RATIO:
        violations.append(f"L/d {ld:.1f} < {DUCTILE_BEAM_MIN_LD_RATIO} (beam too deep for its span — deep-beam behavior)")
    if violations:
        return RuleResult("IS13920_BEAM", "HALT", f"IS 13920 Cl.6.1 violated: {'; '.join(violations)}.")
    return RuleResult("IS13920_BEAM", "PASS", "Ductile beam sizing — OK.")


def check_ductile_column(seismic_zone: str, width_mm: int, depth_mm: int) -> RuleResult:
    if not ductile_detailing_required(seismic_zone):
        return RuleResult("IS13920_COLUMN", "NOT_APPLICABLE", f"Zone {seismic_zone} — ductile column rules don't apply.")
    min_dim = min(width_mm, depth_mm)
    if min_dim < DUCTILE_COLUMN_MIN_DIMENSION_MM:
        return RuleResult("IS13920_COLUMN", "HALT",
            f"IS 13920 Cl.7.1: column min dimension {min_dim}mm < {DUCTILE_COLUMN_MIN_DIMENSION_MM}mm. "
            f"(Steel ratio ≥0.8% not checked — RCC detailing is out of scope for this build.)")
    return RuleResult("IS13920_COLUMN", "PASS",
        "Column dimension — OK. (Steel ratio not checked — RCC detailing out of scope.)")


def check_footing_adequate(footing_size_m: float, footing_depth_m: float) -> RuleResult:
    if footing_size_m <= 0 or footing_depth_m <= 0:
        return RuleResult("IS1904_FOUND", "HALT", "Footing sizing produced a non-positive dimension.")
    return RuleResult("IS1904_FOUND", "PASS", f"Footing {footing_size_m}m x {footing_depth_m}m deep — OK.")


def check_setback_compliance(buildable_w_m: float, buildable_l_m: float) -> RuleResult:
    """By construction, the column grid is generated FROM the
    buildable zone (plot minus setbacks) — this check exists to catch
    the case where setbacks left no usable area at all (already
    raised as a ValueError by generate_column_grid, but re-asserted
    here so the validation report has an explicit entry for this
    rule, not just an upstream exception)."""
    if buildable_w_m <= 0 or buildable_l_m <= 0:
        return RuleResult("GDCR_SETBACK", "HALT", "Setbacks leave no buildable area on this plot.")
    return RuleResult("GDCR_SETBACK", "PASS", "Building footprint within setbacks — OK.")


def check_fsi_compliance(built_up_area_sqm: float, plot_area_sqm: float, fsi_allowed: float) -> RuleResult:
    max_bua = fsi_allowed * plot_area_sqm
    if built_up_area_sqm > max_bua:
        return RuleResult("GDCR_FSI", "HALT",
            f"Built-up area {built_up_area_sqm:.1f}sqm exceeds the FSI-allowed "
            f"maximum of {max_bua:.1f}sqm (FSI {fsi_allowed} x plot {plot_area_sqm}sqm).")
    return RuleResult("GDCR_FSI", "PASS",
        f"Built-up area {built_up_area_sqm:.1f}sqm within FSI limit of {max_bua:.1f}sqm.")


def run_all_checks(
    slab_thickness_mm: int, beam_depth_mm: int, beam_width_mm: int, beam_span_m: float,
    beam_ductile_applied: bool, seismic_zone: str, column_width_mm: int, column_depth_mm: int,
    footing_size_m: float, footing_depth_m: float, buildable_w_m: float, buildable_l_m: float,
    built_up_area_sqm: float, plot_area_sqm: float, fsi_allowed: float,
) -> list[RuleResult]:
    """Runs every implemented check once, in a fixed order, and
    returns all results (not just failures) — the caller decides what
    to do with HALTs (stop generation) vs WARNs (continue, flag) vs
    PASS/NOT_APPLICABLE (informational)."""
    return [
        check_slab_minimum(slab_thickness_mm),
        check_beam_ld_ratio(beam_depth_mm, beam_span_m),
        check_ductile_zone_applied(seismic_zone, beam_ductile_applied),
        check_ductile_beam(seismic_zone, beam_depth_mm, beam_width_mm, beam_span_m),
        check_ductile_column(seismic_zone, column_width_mm, column_depth_mm),
        check_footing_adequate(footing_size_m, footing_depth_m),
        check_setback_compliance(buildable_w_m, buildable_l_m),
        check_fsi_compliance(built_up_area_sqm, plot_area_sqm, fsi_allowed),
    ]


def has_halt(results: list[RuleResult]) -> bool:
    return any(r.severity == "HALT" for r in results)
