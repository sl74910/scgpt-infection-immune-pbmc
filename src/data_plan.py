from __future__ import annotations

from dataclasses import dataclass


@dataclass
class DatasetCandidate:
    name: str
    source: str
    reason: str
    status: str = "candidate"


DATASET_CANDIDATES = [
    DatasetCandidate(
        name="COVID-19 PBMC single-cell dataset",
        source="GEO / CELLxGENE / COVID-19 Cell Atlas",
        reason="Infection context, immune-cell rich, suitable for annotation and reference mapping.",
    ),
    DatasetCandidate(
        name="Healthy PBMC reference dataset",
        source="CELLxGENE / Human Cell Atlas",
        reason="Useful as a reference or baseline for cell-type annotation and mapping.",
    ),
]


def main() -> None:
    for item in DATASET_CANDIDATES:
        print(f"- {item.name}")
        print(f"  source: {item.source}")
        print(f"  reason: {item.reason}")
        print(f"  status: {item.status}")


if __name__ == "__main__":
    main()
