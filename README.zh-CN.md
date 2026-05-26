# scGPT 感染-免疫 PBMC 分析

本仓库是一个正在进行中的复现项目，目标是将单细胞基础模型应用到感染与免疫相关的 PBMC 数据分析中。

当前目标不是宣称已经完成一个生物医学 AI 系统，而是构建一个可复现的项目，用来展示面向生物医学数据分析的实践型 AI 能力：单细胞预处理、参考映射、细胞类型注释、基于模型的嵌入、免疫细胞解释，以及对局限性的谨慎报告。

## 项目方向

**计划主题：** 基于 scGPT 复现感染-免疫 PBMC 单细胞 RNA-seq 数据的细胞注释与参考映射流程。

主要上游项目：

- scGPT: https://github.com/bowang-lab/scGPT

基线 / 对比工具：

- CellTypist: https://github.com/Teichlab/celltypist
- scvi-tools: https://github.com/scverse/scvi-tools
- scanpy: https://github.com/scverse/scanpy

## 为什么做这个项目

目标科研助理岗位强调感染与免疫方向，并提到单细胞转录组学、空间组学、多组学流程和论文发表经验。这个项目旨在把我的 AI 与数据科学背景和生物医学组学工作流连接起来。

实践型 AI 角度包括：

- 使用预训练单细胞基础模型，而不是从零训练大型模型；
- 将感染 / 免疫 PBMC 细胞映射到模型嵌入空间；
- 进行自动或半自动细胞类型注释；
- 将基于模型的注释结果与 marker-based 注释或 CellTypist 注释进行比较；
- 以谨慎、可复现的方式解释免疫细胞群体和感染相关标记基因。

## 计划数据集

优先选择公开的感染-免疫 PBMC 单细胞 RNA-seq 数据集，例如来自 GEO、CELLxGENE 或 COVID-19 Cell Atlas 的 COVID-19 PBMC 数据。

数据集选择标准：

- 公开且可复用；
- PBMC 或免疫细胞富集；
- 包含疾病 / 对照或严重程度标签；
- 提供已处理的 `h5ad` 或 10X matrix 文件，以降低环境配置风险；
- 适合作为一个月内在生信服务器上完成的复现项目。

## 路线图

### 第 1 周：环境与官方教程

- 在生信服务器上配置 conda 环境。
- 安装 PyTorch、scanpy、scGPT、CellTypist 及相关依赖包。
- 跑通一个官方 scGPT 注释或参考映射教程。
- 如可用，下载预训练的 whole-human 或 blood checkpoint。
- 记录环境、命令、硬件、运行时间以及故障修复过程。

### 第 2 周：感染-免疫数据集适配

- 选择并下载一个公开 PBMC 感染数据集。
- 如有需要，将数据转换为 AnnData 格式。
- 运行 scanpy QC、标准化、HVG 选择、PCA、邻居图、UMAP 和 Leiden 聚类。
- 应用 scGPT 嵌入 / 注释 / 参考映射流程。

### 第 3 周：AI 效用与生物医学解释

- 将 scGPT 注释结果与 CellTypist 或 marker-based 注释进行比较。
- 可视化疾病组 / 对照组之间的免疫细胞群体差异。
- 检查与干扰素反应、抗原呈递、细胞因子信号通路、T 细胞、B 细胞、NK 细胞和单核细胞相关的标记基因。
- 记录 AI 在哪些环节有帮助，以及哪些地方仍然需要人工生物学验证。

### 第 4 周：可复现报告

- 整理 notebooks 和 scripts。
- 导出 UMAP、marker 图、注释表和对比指标。
- 撰写真实审慎的项目报告和面试笔记。
- 准备简历版本，将项目描述为复现与评估，而不是临床部署。

## 仓库结构

```text
.
|-- configs/
|   `-- project_config.example.yaml
|-- docs/
|   |-- interview_notes.md
|   |-- resume_bullets.md
|   `-- roadmap.md
|-- notebooks/
|   `-- 00_project_plan.ipynb
|-- src/
|   |-- __init__.py
|   |-- data_plan.py
|   `-- environment_check.py
|-- .gitignore
|-- LICENSE
|-- README.md
|-- README.zh-CN.md
`-- requirements.txt
```

## 当前状态

- 仓库骨架已创建。
- 项目主题已确定。
- 一个月复现计划已起草。
- 不做临床声明，不使用医院私有数据，也不宣称进行了大规模模型训练。

## 简历表述建议

这个项目可以描述为：

> 一个正在计划或进行中的复现项目，使用预训练单细胞基础模型进行感染-免疫 PBMC 数据分析。

不应描述为：

> 已部署的临床 AI 系统、诊断模型，或已完成的大规模生物医学 AI 平台。

## 许可证

本仓库中的原创笔记和脚本采用 MIT License。上游项目和数据集遵循其各自许可证。
