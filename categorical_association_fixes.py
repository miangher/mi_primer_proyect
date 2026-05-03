"""Targeted fixes for CategoricalAssociationAnalyzer V4.4.

Drop-in snippets to integrate in the main script.
"""

from __future__ import annotations

import logging
from typing import Sequence

VALID_P_ADJUST = {
    "none",
    "raw",
    "no",
    "holm",
    "bonferroni",
    "bh",
    "fdr",
    "benjamini-hochberg",
    "benjamini_hochberg",
}


def normalize_p_adjust(method: str, default: str = "holm", logger: logging.Logger | None = None) -> str:
    method_norm = (method or default).strip().lower()
    if method_norm not in VALID_P_ADJUST:
        if logger is not None:
            logger.warning(
                "Método de ajuste de p no reconocido '%s'. Usando '%s'.",
                method,
                default,
            )
        return default
    return method_norm


def validate_pairwise_budget(categories: Sequence[str], hard_limit: int = 120) -> tuple[bool, int]:
    n = len(categories)
    pairs = n * (n - 1) // 2
    return pairs <= hard_limit, pairs


def cleaned_proportion_tables(table):
    """Replacement for proportion_tables with removed dead branch."""
    total = max(float(table.values.sum()), 1.0)
    observed_with_margins = table.copy()
    observed_with_margins["Total"] = observed_with_margins.sum(axis=1)
    observed_with_margins.loc["Total"] = observed_with_margins.sum(axis=0)
    return {
        "observed": table.copy(),
        "observed_with_margins": observed_with_margins,
        "row_percentages": table.div(table.sum(axis=1), axis=0) * 100,
        "column_percentages": table.div(table.sum(axis=0), axis=1) * 100,
        "total_percentages": table / total * 100,
    }
