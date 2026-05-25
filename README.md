# scGPT Infection-Immune PBMC Analysis

This repository is a work-in-progress reproduction project for applying single-cell foundation models to infection and immune PBMC data.

The current goal is not to claim a finished biomedical AI system. The goal is to build a reproducible project that demonstrates practical AI skills for biomedical data analysis: single-cell preprocessing, reference mapping, cell type annotation, model-based embeddings, immune-cell interpretation, and careful reporting of limitations.

## Project Direction

**Planned topic:** Reproducing scGPT-based cell annotation and reference mapping on infection-immune PBMC single-cell RNA-seq data.

Main upstream project:

- scGPT: https://github.com/bowang-lab/scGPT

Baseline / comparison tools:

- CellTypist: https://github.com/Teichlab/celltypist
- scvi-tools: https://github.com/scverse/scvi-tools
- scanpy: https://github.com/scverse/scanpy

## Why This Project

The target research-assistant role emphasizes infection and immunity, and mentions single-cell transcriptomics, spatial omics, multi-omics workflows, and publication experience. This project is designed to connect my AI and data science background with biomedical omics workflows.

The practical AI angle is:

- use a pretrained single-cell foundation model rather than training a large model from scratch;
- map infection/immune PBMC cells into model embeddings;
- perform automated or semi-automated cell type annotation;
- compare model-based annotation with marker-based or CellTypist annotation;
- interpret immune-cell populations and infection-related markers in a cautious, reproducible way.

## Planned Dataset

The preferred dataset will be a public infection-immune PBMC single-cell RNA-seq dataset, such as COVID-19 PBMC data from GEO, CELLxGENE, or COVID-19 Cell Atlas.

Dataset selection criteria:

- public and reusable;
- PBMC or immune-cell enriched;
- includes disease/control or severity labels;
- has processed `h5ad` or 10X matrix files to reduce setup risk;
- suitable for a one-month reproduction project on a bioinformatics server.

## Roadmap

### Week 1: Environment and Official Tutorial

- Set up conda environment on the bioinformatics server.
- Install PyTorch, scanpy, scGPT, CellTypist, and related packages.
- Run one official scGPT annotation or reference-mapping tutorial.
- Download the pretrained whole-human or blood checkpoint if available.
- Record environment, commands, hardware, runtime, and failure fixes.

### Week 2: Infection-Immune Dataset Adaptation

- Select and download a public PBMC infection dataset.
- Convert data to AnnData if needed.
- Run scanpy QC, normalization, HVG selection, PCA, neighbors, UMAP, and Leiden clustering.
- Apply scGPT embeddings / annotation / reference mapping.

### Week 3: AI Utility and Biomedical Interpretation

- Compare scGPT annotation with CellTypist or marker-based annotation.
- Visualize immune-cell populations across disease/control groups.
- Inspect marker genes related to interferon response, antigen presentation, cytokine signaling, T cells, B cells, NK cells, and monocytes.
- Document where AI helps and where manual biological validation is still needed.

### Week 4: Reproducible Report

- Clean notebooks and scripts.
- Export UMAPs, marker plots, annotation tables, and comparison metrics.
- Write an honest project report and interview notes.
- Prepare a resume version that describes the project as reproduction and evaluation, not clinical deployment.

## Repository Structure

```text
.
├── configs/
│   └── project_config.example.yaml
├── docs/
│   ├── interview_notes.md
│   ├── resume_bullets.md
│   └── roadmap.md
├── notebooks/
│   └── 00_project_plan.ipynb
├── src/
│   ├── __init__.py
│   ├── data_plan.py
│   └── environment_check.py
├── .gitignore
├── LICENSE
├── README.md
└── requirements.txt
```

## Current Status

- Repository skeleton created.
- Project topic selected.
- One-month reproduction plan drafted.
- No clinical claims, no private hospital data, and no large-scale model training claims.

## Resume Positioning

This project should be described as:

> A planned or ongoing reproduction project using pretrained single-cell foundation models for infection-immune PBMC data analysis.

It should not be described as:

> A deployed clinical AI system, a diagnostic model, or a completed large-scale biomedical AI platform.

## License

MIT License for this repository's original notes and scripts. Upstream projects and datasets follow their own licenses.
