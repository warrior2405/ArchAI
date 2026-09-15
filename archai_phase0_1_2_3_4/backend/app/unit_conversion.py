"""
Unit conversion — transcribed exactly from Ch5C 5C.3.7's table. Pure
math, no LLM involved, so this is fully real and fully tested here
(unlike the Ollama-dependent parts of Phase 4).

All stored UPP values are SI units (metres, square metres, INR,
litres, watts) — conversion happens once, at extraction time, never
downstream.
"""

FEET_TO_M = 0.3048
INCHES_TO_M = 0.0254
GAJ_TO_SQM = 0.836
SQ_YARD_TO_SQM = 0.836
SQFT_TO_SQM = 0.0929
GUNTHA_TO_SQM = 101.17
ACRE_TO_SQM = 4046.86
LAKH_TO_INR = 100_000
CRORE_TO_INR = 10_000_000
THOUSAND_TO_INR = 1_000
TR_TO_WATTS = 3517


def feet_to_m(value: float) -> float:
    return round(value * FEET_TO_M, 2)


def inches_to_m(value: float) -> float:
    return round(value * INCHES_TO_M, 2)


def gaj_to_sqm(value: float) -> float:
    return round(value * GAJ_TO_SQM, 1)


def sqft_to_sqm(value: float) -> float:
    return round(value * SQFT_TO_SQM, 1)


def sq_yard_to_sqm(value: float) -> float:
    """Same factor as gaj — India's sq yard and gaj are used
    interchangeably in property listings."""
    return round(value * SQ_YARD_TO_SQM, 1)


def guntha_to_sqm(value: float) -> float:
    return round(value * GUNTHA_TO_SQM, 2)


def acre_to_sqm(value: float) -> float:
    return round(value * ACRE_TO_SQM, 1)


def lakh_to_inr(value: float) -> int:
    return round(value * LAKH_TO_INR)


def crore_to_inr(value: float) -> int:
    return round(value * CRORE_TO_INR)


def thousand_to_inr(value: float) -> int:
    return round(value * THOUSAND_TO_INR)


def tr_to_watts(value: float) -> float:
    return round(value * TR_TO_WATTS, 1)
