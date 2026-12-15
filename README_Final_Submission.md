# A Standardized Evaluation Framework for Recommendation Technologies and Consumer Information

**Yiwen Shi · Siyi Zhu | Team 1 | STATS 201, Autumn 2026 | Duke Kunshan University**

## Acknowledgements and author contributions

**Course submission.** Submitted to STATS 201 Introduction to Machine Learning for Social Science, instructed by Prof. Luyao (Sunshine) Zhang, Duke Kunshan University.

**Project acknowledgement.** We thank Prof. Luyao (Sunshine) Zhang for guiding our transition from recommendation failure prediction to standardized comparative evaluation, Shilin Ou for insights into frontier machine learning for social science, and our workshop peers for feedback on measurement, evaluation, and future research directions.

**Team contribution statement.** Yiwen Shi initiated the research topic and led data preparation, measurement design, experimental implementation, statistical analysis, and empirical visualization. Siyi Zhu contributed to behavioral science perspectives, research framing, framework development, interpretation, scientific communication, and research governance. Both authors contributed to research design, manuscript revision, and result verification.

## Poster

[![A0 exhibition poster: standardized comparison of MostPop and Qwen with and without consumer history](./Final_Project/Final_Project_A0_Poster/STATS%20201%20%20A0%20research%20poster.png)](./Final_Project/Final_Project_A0_Poster/STATS%20201%20%20A0%20research%20poster.pdf)

[Open the A0 poster PDF](./Final_Project/Final_Project_A0_Poster/STATS%20201%20%20A0%20research%20poster.pdf) · **Editable team design:** [Canva](https://www.canva.com/design/DAHcXH_A8gQ/fckDMnQu6LInsQMeCVuPtw/edit) (subject to sharing permissions).

## Table of contents

[Final paper](./Final_Project/STATS201_Shi_Yiwen_Zhu_Siyi_Progress_Report_Final_version..pdf) · [A0 poster](./Final_Project/Final_Project_A0_Poster/STATS%20201%20%20A0%20research%20poster.pdf) · [Code and research artifacts](./Final_Project/) · [Project dataset](https://huggingface.co/datasets/DKU-STATS201-Autumn2026/sherry_project_preference_shift_evaluation)

[Question and contribution](#question-and-contribution) · [Data and paper](#data-and-paper) · [Method map](#method-map) · [Frontier comparison](#frontier-comparison) · [Findings and reproduction](#findings-and-reproduction) · [Roadmap and SDG](#roadmap-and-sdg) · [Review and revisions](#review-and-revisions) · [Learning and handoff](#learning-and-handoff) · [Statements and references](#statements-and-references)

## Question and contribution

**Research question.** How can a standardized evaluation framework compare recommendation technologies and quantify the contribution of consumer history to historical recommendation alignment?

**Social science context.** We study category-level shopping histories in the Amazon Long-term subset of AgentRecBench. Consumers exhibit heterogeneous observed interests, while digital platforms must balance personalization quality against information collection costs, computation, and privacy. The intended beneficiaries are recommendation researchers, consumer behavior researchers, and platform analysts.

**Closest published work and contribution.** AgentRecBench (Shang et al., 2025) provides the data and methodological foundation for LLM-based personalized recommendation. Inspired by its direct recommendation approach, we develop a reusable category-level evaluation protocol that holds evaluation consumers, the candidate catalog, and scoring rules constant. Comparing two information conditions within the same LLM configuration helps distinguish the contribution of individual history from broader cross-method differences. Our contribution is the standardized evaluation framework, not a new recommender architecture or a demonstrated improvement in future purchase prediction.

[![Figure 1. Research focus and standardized comparison](./Final_Project/Figures/Figure%201.png)](./Final_Project/Figures/Figure%201.png)

**Project paper.** [Final research report (PDF), December 2026](./Final_Project/STATS201_Shi_Yiwen_Zhu_Siyi_Progress_Report_Final_version..pdf).

**Project repository.** [Course-organization GitHub repository](https://github.com/STATS201-Autumn2026/sherry-project-preference-shift-evaluation) · [Recorded experimental-materials commit `8e930d9ffd4b59046345ae5c1a8211b5cab5b893`](https://github.com/STATS201-Autumn2026/sherry-project-preference-shift-evaluation/tree/8e930d9ffd4b59046345ae5c1a8211b5cab5b893) · [Earlier report and artifacts snapshot `b51a91d391bed7736396f63339ab376eb71fbdc8`](https://github.com/STATS201-Autumn2026/sherry-project-preference-shift-evaluation/tree/b51a91d391bed7736396f63339ab376eb71fbdc8). Relative links in this README point to files in the repository revision being viewed. The submitted report identifies the stable research-resource commit and pinned dataset revision.

## Data and paper

| Major dataset | Hugging Face dataset and revision | Associated dataset paper | Scope and reuse |
|---|---|---|---|
| AgentRecBench — Amazon Long-term | [Dataset card](https://huggingface.co/datasets/SGJQovo/AgentRecBench) · [Revision `288f7f09ca0387e5169a61b219047aea397e4b06`](https://huggingface.co/datasets/SGJQovo/AgentRecBench/tree/288f7f09ca0387e5169a61b219047aea397e4b06) | Shang et al. (2025), *AgentRecBench: Benchmarking LLM agent-based personalized recommender systems*, NeurIPS 38. [DOI](https://doi.org/10.52202/085713-5156) | Historical consumer–item interactions and item metadata. The source repository identifies MIT; applicable upstream data permissions also apply. |
| Project-derived evaluation artifacts | [Project dataset card](https://huggingface.co/datasets/DKU-STATS201-Autumn2026/sherry_project_preference_shift_evaluation) · [Recorded revision `4d81aa26a12f964ab6fa5146b1c52524bfdfb791`](https://huggingface.co/datasets/DKU-STATS201-Autumn2026/sherry_project_preference_shift_evaluation/tree/4d81aa26a12f964ab6fa5146b1c52524bfdfb791) | [This project, final paper](./Final_Project/STATS201_Shi_Yiwen_Zhu_Siyi_Progress_Report_Final_version..pdf) | Aggregate experimental results, candidate categories, measurement summaries, configurations and validation evidence. Individual consumer histories and recommendations are excluded from the public final-project release pending review. |

### Data construction

| Component | Count |
|---|---:|
| Original interactions | 20,265 |
| Original consumers | 2,043 |
| Original unique products | 7,412 |
| Standardized valid interactions | 20,055 (98.96%) |
| Products with valid category mapping | 7,318 (98.73%) |
| Level-2 candidate categories | 62 |
| Evaluation consumers | 200 (1,932 interactions) |
| Disjoint reference consumers | 1,843 (18,123 interactions) |
| Pilot consumers (subset of reference sample) | 20 |

Proportional stratified random sampling (seed 42) uses four history-length strata: 4–6, 7–8, 9–11, and 12+ interactions. The same 200 consumers are evaluated under all three conditions. Data quality checks cover missing values, duplicates, temporal consistency, category coverage and sampling representativeness.

### Measurement and evidence quality

One observation is a consumer's ranked category recommendation list under a given condition. For consumer *u*, let *H* be the distinct historical category set, *R* the top-K recommended category set, and *m* the number of categories in their intersection. We adapt conventional Top-K recommendation metrics to the historical reference (RecBole, n.d.-b).

| Metric | Definition |
|---|---|
| Historical Precision@K | m / K |
| Historical Hit@K | 1 if m > 0; otherwise 0 |
| Historical Recall@K | m / \|H\| |
| Theoretical maximum Precision@K | min(K, \|H\|) / K |
| Ceiling-adjusted Precision@K | m / min(K, \|H\|) |

Metrics are averaged across matched consumers at K = 1, 3, 5. Historical Precision@3 is the primary outcome. The consumer-specific ceiling clarifies structural constraints imposed by the number of distinct historical categories. Historical alignment is not held-out prediction.

[Data and Measurement Notebook](./Final_Project/Final_Project_Data_and_Measurement%20%281%29.ipynb) · [Figure 2](./Final_Project/Figures/Figure_2_Data_and_Measurement.jpg) · [Measurement functions](./Final_Project/src/measurement.py) · [Dataset manifest](https://huggingface.co/datasets/DKU-STATS201-Autumn2026/sherry_project_preference_shift_evaluation/blob/4d81aa26a12f964ab6fa5146b1c52524bfdfb791/Final_Project/configs/dataset_manifest.json)

## Method map

[![Appendix A — Final project method map: data, measurement, three conditions, evaluation, contribution and limitations](./Final_Project/Figures/Appendix_A1_Final.png)](./Final_Project/Figures/Appendix_A1_Final.png)

[Open the GitHub map](./Final_Project/Figures/Appendix_A1_Final.png) · [Editable draw.io source](./Final_Project/Figures/Appendix_A1_Final.drawio) · [Open in diagrams.net](https://app.diagrams.net/?url=https%3A%2F%2Fraw.githubusercontent.com%2FSTATS201-Autumn2026%2Fsherry-project-preference-shift-evaluation%2Fb51a91d391bed7736396f63339ab376eb71fbdc8%2FFinal_Project%2FFigures%2FAppendix_A1_Final.drawio) (repository access may be required).

The final method map traces the research question through data construction, measurement, comparative empirical design, statistical evaluation, contribution and revision. Its key assumption is that observed category histories are an operational reference for historical alignment, not a complete representation of underlying preferences or future behavior. Source: authors' final research design, informed by AgentRecBench (Shang et al., 2025). The editable file is archived at the versioned project snapshot above; a shared collaborative editing link, if required, should be provided through the course channel.

## Frontier comparison

| Condition | Method | Information available |
|---|---|---|
| A — conventional baseline | Category-level MostPop | Category frequencies from 1,843 reference consumers |
| B — frontier without history | Qwen2.5-7B-Instruct | Fixed category catalog; no individual history |
| C — frontier with history | Same Qwen2.5-7B-Instruct | Same catalog plus chronological consumer category history |

All conditions share the 200 evaluation consumers, 62 candidate categories, five distinct ranked outputs, and identical evaluation metrics. The LLM conditions share the model revision, prompt v1.2, fixed randomized candidate order, pipeline v1.3, 4-bit NF4 quantization and constrained greedy decoding. Group A uses a separate popularity reference. A−B is a cross-method comparison, not an isolated causal technology effect; C−B isolates history availability within the specified LLM setup. Computing and deployment costs were not equalized or measured across architectures.

| Metric and unit | Preferred direction | A: MostPop | B: Qwen without history | C: Qwen with history | Evidence and limit |
|---|---|---:|---:|---:|---|
| Historical Precision@3 (%) | Higher | 23.67 | 6.33 | 89.33 | Observed; mean theoretical ceiling 90.50% |
| Historical Hit@3 (%) | Higher | 62.00 | 19.00 | 100.00 | Observed; at least one match |
| Historical Recall@3 (%) | Higher | 21.73 | 4.95 | 75.57 | Observed; coverage of distinct historical categories |
| Formal output validity (%) | Higher | 100 | 100 | 100 | Observed; five distinct valid category IDs |

MostPop outperformed Qwen without history under this protocol. We retain MostPop as a simple benchmark. History-informed Qwen is promising for historical alignment, but its use for future recommendations requires chronological holdout evaluation, cost measurement and privacy review. No future predictive or commercial advantage has been established.

[Method and Evaluation Notebook](./Final_Project/Final_Project_Method_and_Evaluation%20%281%29.ipynb) · [Figure 3](./Final_Project/Figures/Figure_3_Method_and_Evaluation.jpg) · [Formal experiment configuration](https://huggingface.co/datasets/DKU-STATS201-Autumn2026/sherry_project_preference_shift_evaluation/blob/4d81aa26a12f964ab6fa5146b1c52524bfdfb791/Final_Project/configs/formal_experiment_config.json)

## Findings and reproduction

[![Figure 4 — Historical alignment metrics, paired confidence intervals and consumer history-length heterogeneity](./Final_Project/Figures/Figure_4_Combined_Three_Panels.png)](./Final_Project/Figures/Figure_4_Combined_Three_Panels.png)

**Main finding.** Among 200 matched evaluation consumers, providing individual category history increased Qwen's Historical Precision@3 from 6.33% to 89.33%, a paired difference of 83.00 percentage points. MostPop achieved 23.67%. The history-informed LLM approached the mean theoretical ceiling of 90.50%, and its advantage persisted across four history-length strata after ceiling adjustment.

| Paired contrast | Difference (percentage points) | 95% stratified paired bootstrap CI (pp) |
|---|---:|---:|
| C − B (primary) | +83.00 | [79.83, 86.00] |
| C − A | +65.67 | [61.67, 69.67] |
| A − B | +17.33 | [13.67, 21.00] |

Intervals are estimated using 10,000 stratified paired bootstrap resamples. Paired t-tests provide supplementary inference. **Key limitation:** Group C receives the history that defines the evaluation reference. High scores show reproduction of observed preferences, not generalization to unseen purchases or causal effects on purchasing behavior or welfare.

### Figure-to-evidence links

| Paper panel | Original notebook output | Supporting data at recorded project revision |
|---|---|---|
| Figure 4A — overall performance | [Original PDF](./Final_Project/Figures/Original_Results/figure_01_overall_performance.pdf) | [Overall performance summary](https://huggingface.co/datasets/DKU-STATS201-Autumn2026/sherry_project_preference_shift_evaluation/blob/4d81aa26a12f964ab6fa5146b1c52524bfdfb791/Final_Project/results/overall_performance_summary.csv) |
| Figure 4B — paired differences | [Original PDF](./Final_Project/Figures/Original_Results/figure_02_paired_comparisons.pdf) | [Paired statistical comparisons](https://huggingface.co/datasets/DKU-STATS201-Autumn2026/sherry_project_preference_shift_evaluation/blob/4d81aa26a12f964ab6fa5146b1c52524bfdfb791/Final_Project/results/paired_statistical_comparisons.csv) |
| Figure 4C — heterogeneity | [Original PDF](./Final_Project/Figures/Original_Results/figure_03_consumer_heterogeneity.pdf) | [Raw precision](https://huggingface.co/datasets/DKU-STATS201-Autumn2026/sherry_project_preference_shift_evaluation/blob/4d81aa26a12f964ab6fa5146b1c52524bfdfb791/Final_Project/results/history_length_heterogeneity.csv) · [Ceiling-adjusted precision](https://huggingface.co/datasets/DKU-STATS201-Autumn2026/sherry_project_preference_shift_evaluation/blob/4d81aa26a12f964ab6fa5146b1c52524bfdfb791/Final_Project/results/adjusted_precision_heterogeneity.csv) |

### Reproduce Figure 4A

| To reproduce one result | Project instructions |
|---|---|
| Start | Google Colab with a compatible GPU. The recorded runtime used Tesla T4, Transformers 4.57.1, Accelerate 1.16.0 and bitsandbytes 0.50.2. See [requirements.txt](./Final_Project/requirements.txt) for recorded dependencies and PyTorch/CUDA notes. The dependency file is an inventory, not a fully locked environment. |
| Run | Run [Notebook 1](./Final_Project/Final_Project_Data_and_Measurement%20%281%29.ipynb) from the beginning with the pinned AgentRecBench revision. Export `STATS201_Data_Package.zip`. Run [Notebook 2](./Final_Project/Final_Project_Method_and_Evaluation%20%281%29.ipynb) from the beginning and upload that ZIP when requested. Use pinned Qwen revision `a09a35458c702b33eeacc393d103063234e8bc28`. Execute through named Cells 42–43 (user-level metrics and summary), 44–46 (paired inference and heterogeneity), 47–48 (visualization). Cells 49–50 produce the other panels; Cell 54 exports results. Runtime varies by GPU and environment; no verified end-to-end duration is claimed. |
| Check | Verify 200 matched consumers per group, 100% formal output validity, 62 candidates, and Precision@3 values of 0.236667, 0.063333 and 0.893333. Compare generated `figure_01_overall_performance.pdf` and `overall_performance_summary.csv` with the archived originals. |

The public aggregate release can also be used to reconstruct the summary figures without rerunning GPU inference. It cannot independently regenerate consumer-level bootstrap resamples; full reproduction requires reconstructing the standardized inputs from the pinned upstream dataset, subject to access and reuse terms. Exact LLM outputs may vary by runtime.

**Implementation and checks.** [Measurement utility](./Final_Project/src/measurement.py) · [Constrained decoding](./Final_Project/src/constrained_decoding.py) · [Formal output validation](https://huggingface.co/datasets/DKU-STATS201-Autumn2026/sherry_project_preference_shift_evaluation/blob/4d81aa26a12f964ab6fa5146b1c52524bfdfb791/Final_Project/results/formal_experiment_validation.csv) · [RecBole validation report](https://huggingface.co/datasets/DKU-STATS201-Autumn2026/sherry_project_preference_shift_evaluation/blob/4d81aa26a12f964ab6fa5146b1c52524bfdfb791/Final_Project/external_validation/validation_report.json). Our category-level MostPop implementation was checked against RecBole v1.2.1's Pop counting/scoring implementation; we do not claim to have run a full independent RecBole training pipeline.

## Roadmap and SDG

[![Appendix B — From standardized evaluation to future recommendation research](./Final_Project/Figures/Appendix%20B.png)](./Final_Project/Figures/Appendix%20B.png)

[Open Appendix B](./Final_Project/Figures/Appendix%20B.png) · [Editable draw.io source](./Final_Project/Figures/Appendix%20B.drawio)

**Draft → Final.** Our initial roadmap focused on predicting LLM recommendation failures using consumer behavioral heterogeneity and temporal preference shifts. Although null adjustment improved behavioral measurement, additional behavioral features did not consistently outperform the naive predictive baseline. Instructor guidance and team self-review redirected the project toward standardized comparative evaluation before more complex prediction and optimization. The overlap between historical inputs and the scoring reference motivates chronological holdout evaluation.

Peer feedback also motivates cookie-consent-aware personalization and potential collaboration on robotic shopping assistants. All future extensions are **proposed, not completed experiments**.

| Empirical purpose | Next question and design | Evaluation check |
|---|---|---|
| Data and measurement | Add diversity, novelty, prices and consumer reviews where available and permitted | Data coverage, measurement validity and leakage |
| Explanation | Compare alternative information inputs across history-length, diversity and behavioral heterogeneity groups | Matched comparisons and subgroup uncertainty |
| Prediction | Predict future purchase categories using chronological holdout | Held-out Precision@3 and Hit@3 against fixed baselines |
| Causal inference | Randomize access to consented information among consenting participants | Effects on actual consumer choices and satisfaction |
| Optimization | Compare cookie-consent-aware personalization policies under equal resource constraints | Recommendation quality, personal-data usage and computation |
| Frontier methods | Test adaptive history selection; explore reinforcement learning, LLM-based agents and robotic shopping assistants | Held-out prediction; future evaluation of recommendation relevance, task completion and human effort |

### First feasible frontier test

Compare diversity-aware adaptive history selection within Qwen2.5-7B-Instruct against fixed recent-history Qwen and the conventional MostPop baseline. The frontier change is selection of historical interactions rather than model architecture: prioritize recent interactions from distinct categories, fill remaining slots by recency, and retain chronological order. Fixed recent-history Qwen uses the most recent available interactions under the same cap.

- **Fixed cases:** Freeze eligible consumers from the original 200-consumer evaluation cohort with at least two chronological interactions; reserve their final 20% of interactions (rounded up) as evaluation targets. All methods share the same 62 candidate categories, held-out targets and scoring rules.
- **Fixed LLM budget:** At most 10 pre-target interactions, 4,096 input tokens, 128 output tokens and one inference per consumer in each LLM condition. Hold model revision, candidate ordering, prompt structure and decoding settings constant. MostPop uses only reference interactions available before the relevant evaluation cutoff.
- **Metrics:** Held-out Precision@3 (%) and Hit@3 (%) against distinct held-out categories; higher is better for both.
- **Decision rule:** Advance adaptive selection if mean held-out Precision@3 improves by at least 2 percentage points over fixed-history Qwen, the paired 95% confidence interval for improvement lies entirely above zero, and Hit@3 does not decline. Otherwise, retain the strongest validated baseline or revisit measurement and selection design. Compare both LLM methods with MostPop before considering deployment.
- **Feasible next step and resources:** Yiwen Shi will lead data preparation, implementation and metric verification with Siyi Zhu contributing to design and interpretation. Freeze the temporal split, audit information leakage, and extend the existing notebooks using the pinned data and model configuration and a compatible GPU setup.

Reinforcement learning, LLM-based agents and robotic shopping assistants are longer-term extensions, not evaluated methods in the current paper.

**SDG connection.** [SDG 9 — Industry, Innovation and Infrastructure, Target 9.5](https://sdgs.un.org/goals/goal9). The framework potentially supports transparent research and technological evaluation for consumers, researchers and retail platforms. The proposed project-level indicator is held-out Precision@3 under a fixed personal-information budget, not an official UN indicator. The main trade-off is recommendation quality versus personal-data exposure and computation. Whether offline performance generalizes to real consumer decisions remains uncertain. No future predictive improvement or direct SDG impact has been measured.

## Review and revisions

**Review given.** The team reviewed a peer project on robotic world-model upgrades. We appreciated its distinction between completed robot work and human effort and questioned whether better task performance necessarily implies lower operating costs. We proposed comparing successful task completion and human intervention time per completed task before and after an upgrade under matched conditions. Success would require reduced human intervention without compromising task quality. Identifiable private peer-evaluation materials remain in the course channel.

**Review received and responses.**

- **Cookie consent and consumer privacy — Adapted.** Recommendation effectiveness alone → joint evaluation of personalization quality and responsible information use. The controlled history-on/off comparison motivates consent-aware information-access policies. See Appendix B (Optimization) and Figure B1. Actual privacy outcomes have not yet been tested.
- **Robotic shopping assistants — Adapted.** Standalone recommendation evaluation → potential interdisciplinary evaluation of recommendation relevance, robot task completion and human assistance. See Appendix B (Frontier methods) and Figure B1. This remains a proposed joint pilot rather than a completed collaboration or experiment.
- **Earlier workshop suggestions on richer information inputs and adaptive recommendation — Deferred.** Immediate expansion of prices, reviews and adaptive policies → staged evaluation after chronological validation. The current experiment preserves controlled history access; Appendix B documents these proposed extensions.

**Instructor guidance and team self-review.** Earlier behavioral models did not consistently outperform the naive predictive baseline. The team therefore replaced second-stage failure prediction with a controlled A/B/C benchmark. Figures 3–4 document the final design and historical-alignment results.

| Reviewed part | Decision and reason | Location and verification / next step |
|---|---|---|
| Paper, findings, figures | Replace failure-risk prediction with standardized category-level evaluation because the earlier behavioral models did not consistently outperform the naive predictor | [Final paper](./Final_Project/STATS201_Shi_Yiwen_Zhu_Siyi_Progress_Report_Final_version..pdf), Figures 1–4; verified against formal results |
| Appendices A–B | Replace the old method map; specify a fixed-budget chronological holdout and incorporate privacy-aware personalization and potential robotic shopping assistance | [Appendix A](./Final_Project/Figures/Appendix_A1_Final.png) · [Appendix B](./Final_Project/Figures/Appendix%20B.png) |
| Appendices C–D | Record the feedback-driven methodological decision, individual contributions and learning outcomes | Individual reflection materials are handled through the course submission channel; public summary below |
| Code and experiment | Introduce disjoint reference/evaluation samples, validated MostPop, matched conditions, output constraints and paired inference | [Both notebooks and utilities](./Final_Project/); formal output validity 100% |
| Dataset and open science | Retain AgentRecBench as the source for continuity; replace final release materials with versioned aggregate results and configurations, restrict consumer-level data | [Project dataset](https://huggingface.co/datasets/DKU-STATS201-Autumn2026/sherry_project_preference_shift_evaluation); verify access and permissions before wider reuse |
| Teaching unit | Use the historical-reference distinction as an exercise in measurement validity; document access and reuse restrictions | [Reusable teaching activity below](#reusable-teaching-unit) |
| A0 poster | Redesign around the framework, main Precision@3 comparison and paired differences, rather than the previous predictive model | [Poster PDF](./Final_Project/Final_Project_A0_Poster/STATS%20201%20%20A0%20research%20poster.pdf); values match the formal experiment |
| Statements and references | Update sources, research claims, AI-use disclosure and rerun instructions to match the final design | Final paper, References and Statements; see the disclosures below |

### Previous research iterations

Earlier work remains available for transparent documentation of the research process. It is not evidence for the final A/B/C comparison. See the [archived original root README at the pre-update commit](https://github.com/STATS201-Autumn2026/sherry-project-preference-shift-evaluation/blob/b51a91d391bed7736396f63339ab376eb71fbdc8/README.md), [initial exploration notebook](./original_exploration_notebook.ipynb), [preference shift pilot](./preference_shift_pilot.ipynb), [Attempt 2](./attempt2/) and [Attempt 3](./Attempt3_GitHub_ready/).

## Learning and handoff

### Intellectual growth

**Yiwen Shi.** The Week 6 self-review workshop changed her research priority from extending the failure predictor to establishing valid measurement and standardized comparative evaluation. The baseline results reinforced the importance of matching research methods to the claims the available evidence supports.

**Siyi Zhu.** The Week 6 workshop helped her distinguish theoretically meaningful behavioral explanations from empirically supported predictions. The project strengthened her ability to connect behavioral science with controlled machine-learning evaluation.

### Professional growth and handoff

**Yiwen Shi** contributed to a reproducible recommendation benchmarking pipeline for future consumer analytics and platform evaluation. Before handoff, she would verify data permissions, rerun the benchmark in a clean computational environment, and check reproduction of Figure 4A.

**Siyi Zhu** contributed to an evidence-based recommendation evaluation report that communicates consumer insights, methodological limitations and personalization trade-offs to research and business audiences. Before handoff, she would verify the reported findings, communicate their limitations, and recommend further validation on unseen interactions.

These are intended future professional uses, not completed external deployments. Individual reflections are submitted through the course channel.

**Poster resources (two URLs):** [A0 poster PDF](./Final_Project/Final_Project_A0_Poster/STATS%20201%20%20A0%20research%20poster.pdf) · [Editable Canva design](https://www.canva.com/design/DAHcXH_A8gQ/fckDMnQu6LInsQMeCVuPtw/edit).

### Reusable teaching unit

**Title:** Historical alignment is not prediction. **Audience:** STATS 201 course assessment; the activity is written at an introductory machine learning for social science level. **Objective:** distinguish a recommendation metric from the empirical claim it can support. **Suggested duration:** 10–15 minutes. [Measurement implementation](./Final_Project/src/measurement.py) · [Figure 2](./Final_Project/Figures/Figure_2_Data_and_Measurement.jpg).

**Activity.** A hypothetical consumer has historical categories {A, B, C, D}. A recommender returns the ordered list [A, B, E]. At K = 3, calculate Historical Precision, Hit, Recall and ceiling-adjusted precision. Then consider whether a model given this same history can be evaluated as a predictor of future purchases using these scores. Propose one design that would test predictive generalization.

**Answer and verification.** The match count is 2, Precision@3 = 2/3, Hit@3 = 1, Recall@3 = 2/4, theoretical maximum Precision@3 = 1, and ceiling-adjusted Precision@3 = 2/3. These scores measure alignment with the known history, not prediction of an unseen purchase. A chronological split must withhold future interactions from the model input and evaluate recommendations against those unseen interactions. Ask students to repeat the calculation for a two-category history to see why the theoretical ceiling depends on history diversity.

**Reuse terms.** This teaching unit is provided as a course-submission artifact for review and assessment. The authors do not offer it for external teaching use, including non-commercial teaching, and do not grant a general license to reuse, adapt, distribute, or republish it. Any additional use requires separate permission from the authors. Third-party materials remain subject to applicable permissions.

## Statements and references

**Course-project disclaimer.** The authors are responsible for the analysis and interpretations in this student project. Results are limited to the selected dataset, 200 evaluation consumers, model configurations and information conditions. Historical alignment does not establish future purchase prediction, causal effects on consumer behavior, consumer satisfaction or commercial effectiveness.

**Responsible AI.** Qwen2.5-7B-Instruct generates recommendation rankings as part of the empirical experiment. ChatGPT (GPT-6.2, November–December 2026) assisted with research design, coding, debugging, interpretation, academic writing, visualization and reproducibility documentation. The authors reviewed and revised AI-assisted materials, verified findings against experimental outputs, and retained responsibility for the research design, analysis, interpretation and final submission. Consumer privacy, recommendation bias, and misinterpretation of historical alignment as predictive validity are key risks. Category-level representation and restricted publication of consumer-level records reduce some privacy risks but do not eliminate them. Future subgroup evaluation, chronological validation and privacy-aware personalization are proposed before practical deployment.

**Open science.** The [project materials in the repository revision being viewed](./Final_Project/) provide the paper, notebooks, implementation utilities, figures, editable research diagrams, dependencies and poster. The earlier [archived project snapshot](https://github.com/STATS201-Autumn2026/sherry-project-preference-shift-evaluation/tree/b51a91d391bed7736396f63339ab376eb71fbdc8/Final_Project) remains available for provenance. The [recorded project dataset revision](https://huggingface.co/datasets/DKU-STATS201-Autumn2026/sherry_project_preference_shift_evaluation/tree/4d81aa26a12f964ab6fa5146b1c52524bfdfb791) contains aggregate data and documented configurations. See [Findings and reproduction](#findings-and-reproduction) for a figure-level rerun procedure. The [source dataset revision](https://huggingface.co/datasets/SGJQovo/AgentRecBench/tree/288f7f09ca0387e5169a61b219047aea397e4b06), [model revision](https://huggingface.co/Qwen/Qwen2.5-7B-Instruct/tree/a09a35458c702b33eeacc393d103063234e8bc28) and [RecBole v1.2.1](https://github.com/RUCAIBox/RecBole/tree/v1.2.1) identify the upstream resources. AgentRecBench's repository identifies MIT, and Qwen2.5-7B-Instruct identifies Apache 2.0. Reuse remains subject to upstream permissions; public final-project consumer-level records remain restricted pending review. Project code licensing is not yet confirmed. Availability on GitHub is not itself a grant of an open-source license.

**Individual honor pledge.** “I have neither given nor received any unacknowledged aid on this project.” As recorded on the team's poster: Yiwen Shi — December 5, 2026; Siyi Zhu — December 5, 2026. Each author's affirmation remains their own responsibility.

### References and visual permissions

- Dettmers, T., Pagnoni, A., Holtzman, A., & Zettlemoyer, L. (2023). QLoRA: Efficient finetuning of quantized LLMs. *Advances in Neural Information Processing Systems, 36*. [Proceedings](https://www.proceedings.com/075280-0441.html).
- Efron, B., & Tibshirani, R. J. (1993). *An introduction to the bootstrap*. Chapman & Hall. https://doi.org/10.1201/9780429246593
- Qwen Team. (2024). *Qwen2.5-7B-Instruct* [Large language model]. Hugging Face. [Pinned model version](https://huggingface.co/Qwen/Qwen2.5-7B-Instruct/tree/a09a35458c702b33eeacc393d103063234e8bc28).
- RecBole. (n.d.-a). *Pop*. RecBole documentation. https://recbole.io/docs/user_guide/model/general/pop.html
- RecBole. (n.d.-b). *recbole.evaluator.metrics*. RecBole documentation. https://recbole.io/docs/recbole/recbole.evaluator.metrics.html
- SGJQovo. (n.d.). *AgentRecBench* (Revision `288f7f09ca0387e5169a61b219047aea397e4b06`) [Data set]. Hugging Face. [Pinned dataset version](https://huggingface.co/datasets/SGJQovo/AgentRecBench/tree/288f7f09ca0387e5169a61b219047aea397e4b06).
- Shang, Y., Liu, P., Yan, Y., Wu, Z., Sheng, L., Yu, Y., Jiang, C., Zhang, A., Xu, F., Wang, Y., Zhang, M., & Li, Y. (2025). AgentRecBench: Benchmarking LLM agent-based personalized recommender systems. *Advances in Neural Information Processing Systems, 38*. https://doi.org/10.52202/085713-5156
- Zhao, W. X., Mu, S., Hou, Y., Lin, Z., Chen, Y., Pan, X., Li, K., Lu, Y., Wang, H., Tian, C., Min, Y., Feng, Z., Fan, X., Chen, X., Wang, P., Ji, W., Li, Y., Wang, X., & Wen, J.-R. (2021). RecBole: Towards a unified, comprehensive and efficient framework for recommendation algorithms. In *Proceedings of the 30th ACM International Conference on Information & Knowledge Management* (pp. 4653–4664). Association for Computing Machinery. https://doi.org/10.1145/3459637.3482016
- United Nations. *Sustainable Development Goal 9: Industry, innovation and infrastructure*. https://sdgs.un.org/goals/goal9

Figures 1–4, Appendices A–B and the poster research visuals are the authors' conceptual designs and calculations informed by AgentRecBench. Figure 4 combines the original notebook plots; the original plots and editable diagrams are linked above. External data, models, code and the course poster template are credited to their respective creators and remain subject to their permissions.

**University mark.** The bilingual Duke Kunshan University mark in the poster identifies the course affiliation. DKU retains rights to its logo. [DKU Communications and Brand Identity Guide](https://www.dukekunshan.edu.cn/media/) · [Original logo artwork](https://www.dukekunshan.edu.cn/images/uploads/2021/08/large_dku-Logo-e1649298929570.png).
