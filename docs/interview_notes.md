# Interview Notes

## How to Explain the Project

This is an AI + bioinformatics reproduction project. I chose scGPT because it is a single-cell foundation model, and the target role mentions single-cell transcriptomics and multi-omics analysis. My goal is to use a pretrained model for practical tasks: cell embedding, cell type annotation, reference mapping, and immune-cell interpretation on public infection-related PBMC data.

## What AI Adds

Traditional scanpy workflows rely heavily on dimensionality reduction, clustering, and manual marker inspection. scGPT adds a pretrained model representation learned from large-scale single-cell data. In this project, I want to test whether that representation can help with cell annotation, reference mapping, and cross-dataset transfer in infection-immune PBMC data.

## Why Not Train a Large Model

Training a single-cell foundation model from scratch is not realistic for a one-month project. The practical and honest approach is to use a pretrained checkpoint, reproduce the official workflow, and evaluate it on a public infection-immune dataset.

## How to Avoid Overclaiming

Do not say:

- I built a clinical AI diagnostic system.
- I trained a large biomedical foundation model.
- I validated the model on hospital data.

Say:

- I reproduced and evaluated a pretrained single-cell foundation model workflow.
- I used public infection-immune PBMC data.
- I compared model-based annotation with practical baselines.
- I focused on reproducible analysis and biological interpretation.

## Likely Questions

### Why scGPT?

Because it connects AI foundation models with single-cell omics. It is more relevant to infection and immune research than a generic classification project, and it matches the JD's single-cell and multi-omics keywords.

### What is reference mapping?

Reference mapping means projecting query cells onto a reference atlas or pretrained representation, then transferring labels or comparing cell states. It is useful when new infection samples need to be interpreted against known immune-cell references.

### What baseline will you use?

scanpy marker-based annotation and CellTypist. CellTypist is especially useful for immune-cell annotation and provides a realistic comparison for scGPT.

### What are the main risks?

Environment setup, checkpoint availability, dataset size, GPU memory, and metadata quality. I plan to start with official tutorials, then use a processed public h5ad dataset to reduce risk.

### How does this help a wet-lab-oriented research group?

It can help convert single-cell expression data into interpretable cell populations, marker plots, cell-state differences, and figures for papers or project reports. It does not replace wet-lab validation, but it can support hypothesis generation and data interpretation.
