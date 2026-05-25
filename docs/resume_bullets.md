# Resume Bullets

## Current Honest Version

This version can be used while the repository is still in the planning / early reproduction stage.

**scGPT 感染免疫单细胞转录组复现项目｜AI + 生物信息学方向项目**  
技术栈：Python、PyTorch、scanpy、AnnData、scGPT、CellTypist、single-cell RNA-seq  
- 搭建面向感染免疫 PBMC 数据的单细胞基础模型复现项目，围绕 scGPT 的细胞嵌入、细胞类型注释与 reference mapping 流程进行学习和复现。  
- 规划使用公开 COVID-19/PBMC 单细胞数据，结合 scanpy 完成质控、归一化、降维聚类和 UMAP 可视化，并用 CellTypist/marker-based annotation 作为对照。  
- 项目重点体现 AI 在组学数据分析中的实用价值：利用预训练单细胞模型辅助细胞注释、参考映射和免疫细胞亚群解释，而非从零训练大模型或构建临床诊断系统。  
- 当前已完成项目选型、技术路线、仓库结构和一个月复现计划，后续将在生信服务器上补充运行结果、图表和方法评估。  

## Stronger Version After Reproduction

Use this only after the scGPT workflow is actually reproduced and figures are generated.

**基于 scGPT 的感染免疫 PBMC 单细胞转录组注释与参考映射复现**  
技术栈：Python、PyTorch、scanpy、AnnData、scGPT、CellTypist、single-cell RNA-seq  
- 复现单细胞基础模型 scGPT 的 annotation/reference mapping 流程，基于公开感染免疫 PBMC 单细胞数据完成细胞嵌入、细胞类型注释和 UMAP 可视化。  
- 使用 scanpy 完成 h5ad/10X 数据读取、质控、归一化、HVG、PCA/UMAP 等标准单细胞预处理，并对比 scGPT、CellTypist 与 marker-based 注释结果。  
- 围绕感染/健康对照或疾病严重程度分组，分析 T cell、B cell、NK cell、monocyte 等免疫细胞亚群比例和 interferon response、antigen presentation、cytokine signaling 等 marker 表达。  
- 沉淀可复现 notebook、运行环境、结果图表和方法局限说明，项目定位为公开数据复现与 AI 模型评估，不涉及医院私有数据或临床部署。  

## One-Line Resume Link Text

GitHub: scGPT infection-immune PBMC reproduction project, focused on pretrained single-cell foundation models for cell annotation and immune-cell interpretation.
