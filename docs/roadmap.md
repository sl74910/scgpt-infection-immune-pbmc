# Roadmap

## Month Goal

Build a reproducible single-cell AI project around scGPT and infection-immune PBMC data. The expected output is not a new foundation model, but a clear reproduction and evaluation workflow that shows practical AI usage in biomedical omics analysis.

## Week 1: Reproduce Official scGPT Workflow

Tasks:

- Create conda environment on the bioinformatics server.
- Install scGPT-related dependencies.
- Run an official annotation or reference-mapping tutorial.
- Save runtime notes, package versions, and hardware information.

Expected outputs:

- Environment setup notes
- Tutorial notebook
- First UMAP / annotation result
- Known problems and fixes

## Week 2: Select Infection-Immune PBMC Dataset

Tasks:

- Select a public COVID-19 or infection-related PBMC scRNA-seq dataset.
- Prefer processed `h5ad` if available.
- Run scanpy preprocessing: QC, normalization, HVG, PCA, neighbors, UMAP, clustering.
- Prepare metadata fields: disease/control, severity, batch, sample, cell type if available.

Expected outputs:

- Dataset card
- Preprocessing notebook
- QC plots
- Baseline scanpy UMAP

## Week 3: Apply scGPT and Compare Baselines

Tasks:

- Run scGPT embedding, annotation, or reference mapping.
- Run CellTypist as a practical baseline.
- Compare scGPT annotation with CellTypist and marker-based labels.
- Inspect immune-cell marker genes.

Expected outputs:

- scGPT UMAP
- CellTypist UMAP
- Annotation agreement table
- Marker dotplot / violin plot

## Week 4: Infection-Immune Interpretation and Reporting

Tasks:

- Compare immune-cell population proportions between disease/control groups.
- Inspect interferon response, antigen presentation, cytokine signaling, T/NK/B/monocyte markers.
- Summarize where AI helps and where biological validation is still needed.
- Write final README, resume bullets, and interview notes.

Expected outputs:

- Final report
- Figures
- Result tables
- Resume bullets
- Interview Q&A

## Stretch Goals

- Add scVI/scANVI integration as a deep generative model baseline.
- Add pathway enrichment with gseapy or clusterProfiler.
- Add Snakemake or Nextflow workflow.
- Add Docker or environment lock file.
