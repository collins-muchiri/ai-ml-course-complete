# Decision-first one-page notes: AI/ML Course Complete

**Scope:** all 27 units across four levels. Each unit is a compact one-page decision note, with a plain-language main lane and a collapsible formalism lane.

**Teaching sequence:** start from a real course artefact, inspect the decision it supports, explain the concept needed to make that decision, name the common wrong intuition, then produce evidence. Use the course notebook, project brief and assessment for full practice.

**Data integrity:** unit datasets and sample outputs are training artefacts. Do not label a generated or synthetic example as a field result. Keep the held-out test data separate from model selection.

## Unit 01: Python Foundations

**After this note, you can inspect a small data file, state its schema and produce a reproducible summary.**

### Start with the artefact

Start from the unit's starter notebook and the House Prices capstone data dictionary. Read the column names, types, missing-value conventions and target definition before writing a loop or model.

### Main lane: plain language

Python is the tool. Your first job is to establish what one row represents, what each column means and which values are missing.

**Common wrong intuition:** A successful import does not prove that the file was interpreted correctly.

**Produce:** a schema summary, clean script and reproducible output.

<details>
<summary>Optional formalism lane</summary>

Treat the dataset as a typed relation X in R^(n x p) plus a target y. Validate schema, key uniqueness, missingness and row count before transformations.

</details>

---

## Unit 02: NumPy Numerical Computing

**After this note, you can use array shape and broadcasting deliberately in a numerical calculation.**

### Start with the artefact

Start with an actual feature matrix from the beginner notebook. Print `X.shape`, `X.dtype` and a few rows before calculating a mean or matrix product.

### Main lane: plain language

NumPy operates on arrays, so shape and type determine which operations are meaningful.

**Common wrong intuition:** Two arrays with compatible shapes can still represent different entities or units.

**Produce:** a shape-annotated calculation with a test.

<details>
<summary>Optional formalism lane</summary>

For X in R^(n x p), axis=0 aggregates across observations and axis=1 across features. Broadcasting follows trailing-dimension compatibility, not semantic meaning.

</details>

---

## Unit 03: pandas Data Wrangling

**After this note, you can produce a clean analysis table without changing the row's meaning.**

### Start with the artefact

Start with the unit's `tips` and `penguins` examples. Inspect `info()`, missingness and key columns; compare a left join's row count before and after the merge.

### Main lane: plain language

Every operation should preserve or explicitly change the table's grain. Write down the rule before filling, dropping or joining rows.

**Common wrong intuition:** Dropping missing rows is not a neutral default, and merging on a non-unique key can inflate totals.

**Produce:** clean data frame, missingness decision and merge audit.

<details>
<summary>Optional formalism lane</summary>

For key K, check uniqueness on the one-side before a many-to-one merge; document null policy and validate expected row cardinality.

</details>

---

## Unit 04: Data Visualization

**After this note, you can choose and label a chart that supports the reader's decision.**

### Start with the artefact

Start with the unit's `tips` dataset. Compare tip distributions by day and smoker group; choose a box plot for distributions or a point/interval view for means, not a chart chosen for decoration.

### Main lane: plain language

A chart is a visual argument. Its scales, grouping and uncertainty should match the question.

**Common wrong intuition:** A chart can be technically correct and still mislead through an unexplained scale, missing unit or hidden denominator.

**Produce:** one accessible chart, takeaway title and source caption.

<details>
<summary>Optional formalism lane</summary>

Specify visual mappings as a function of variables and scales; distinguish an estimate from its uncertainty and show the sample size where it affects interpretation.

</details>

---

## Unit 05: Linear Algebra

**After this note, you can explain what a matrix operation does to observations and features.**

### Start with the artefact

Start with a standardised feature matrix and a coefficient vector from the course notebook. Check dimensions before calculating `X @ beta`; interpret the output as one prediction per row.

### Main lane: plain language

A matrix is an organised set of numbers with a meaning attached to each row and column.

**Common wrong intuition:** A matrix multiplication that runs is not proof the features are aligned or measured on comparable scales.

**Produce:** dimension check and annotated numerical output.

<details>
<summary>Optional formalism lane</summary>

For X in R^(n x p) and beta in R^p, X beta is in R^n. Rank, conditioning and scaling affect whether an inverse or solver is numerically stable.

</details>

---

## Unit 06: Probability and Statistics

**After this note, you can translate a base rate and sample result into an honest statement of uncertainty.**

### Start with the artefact

Start with a binary outcome table. Calculate prevalence and show how a test with fixed sensitivity/specificity behaves when the base rate changes.

### Main lane: plain language

The same test result can mean different things in populations with different prevalence.

**Common wrong intuition:** A high sensitivity does not imply that most positive results are true positives.

**Produce:** worked probability table and uncertainty note.

<details>
<summary>Optional formalism lane</summary>

Bayes' rule: P(A|B)=P(B|A)P(A)/P(B). Distinguish population parameters, sample estimates and sampling distributions.

</details>

---

## Unit 07: Regression and Classification

**After this note, you can choose a baseline and explain what the fitted model learns.**

### Start with the artefact

Start with the course's labelled classification dataset and the House Prices regression task. Define the prediction target, prediction time and the baseline before fitting a model.

### Main lane: plain language

Regression predicts a number; classification predicts a category or score used to make a decision. Neither automatically explains cause.

**Common wrong intuition:** A fitted coefficient or feature weight is not automatically a causal effect.

**Produce:** baseline comparison and bounded model interpretation.

<details>
<summary>Optional formalism lane</summary>

For regression, minimise a stated loss such as sum_i (y_i-yhat_i)^2. For classification, specify the decision threshold and cost of false positives and false negatives.

</details>

---

## Unit 08: Model Evaluation

**After this note, you can choose a metric and threshold that reflect the cost of errors.**

### Start with the artefact

Start with the breast-cancer confusion matrix used in the unit. Count true positives, false positives, false negatives and true negatives before quoting accuracy.

### Main lane: plain language

A metric describes a particular kind of success. Choose it based on what a wrong prediction costs.

**Common wrong intuition:** Accuracy can look excellent when a model misses almost every rare positive case.

**Produce:** confusion matrix, threshold comparison and CV summary.

<details>
<summary>Optional formalism lane</summary>

Precision=TP/(TP+FP), recall=TP/(TP+FN), F1=2PR/(P+R). Report the threshold, positive class, class balance and cross-validation design.

</details>

---

## Unit 09: Decision Trees and Random Forests

**After this note, you can explain why a forest may generalise better than one deep tree.**

### Start with the artefact

Start with the unit's tree diagram and training/test score comparison. Inspect a shallow tree's split rules and the change when depth is unrestricted.

### Main lane: plain language

A tree makes a sequence of simple decisions. A forest averages many trees that see different samples and feature subsets.

**Common wrong intuition:** A complicated tree that perfectly fits training data is not a stronger model by default.

**Produce:** tree visual, OOB or CV result and error analysis.

<details>
<summary>Optional formalism lane</summary>

CART selects splits that reduce weighted impurity. Random forests reduce variance through bootstrap sampling and feature subsampling; correlated trees reduce the benefit.

</details>

---

## Unit 10: Gradient Boosting

**After this note, you can show how successive learners correct residual mistakes without overfitting.**

### Start with the artefact

Start with a boosting experiment that records training and validation loss as the number of trees increases. Identify the point where validation performance stops improving.

### Main lane: plain language

Boosting adds learners in stages. Each stage improves the current model, but later stages can begin fitting noise.

**Common wrong intuition:** More boosting rounds do not guarantee better future performance.

**Produce:** loss curve, tuned configuration and early-stopping decision.

<details>
<summary>Optional formalism lane</summary>

An additive model F_m(x)=F_(m-1)(x)+eta*h_m(x) depends on learning rate eta, tree complexity and validation procedure.

</details>

---

## Unit 11: Clustering and Dimensionality Reduction

**After this note, you can decide whether groups in the data are stable and interpretable.**

### Start with the artefact

Start with a cluster-profile table: cluster size, feature medians, missingness and original units. Compare scaled and unscaled results before naming any segment.

### Main lane: plain language

Clustering groups observations using a chosen distance and feature space. The labels are a summary created by the analyst.

**Common wrong intuition:** A cluster is not automatically a real-world category or a risk class.

**Produce:** cluster profile, stability check and interpretation limits.

<details>
<summary>Optional formalism lane</summary>

K-means minimises within-cluster sum of squares. PCA projects onto eigenvectors of the covariance structure; scaling determines the relative influence of features.

</details>

---

## Unit 12: Feature Engineering

**After this note, you can create predictors that would genuinely exist at prediction time.**

### Start with the artefact

Start with the prediction timestamp and one raw record. Draw a cutoff line: values recorded after that time cannot be features for the prediction.

### Main lane: plain language

A good feature represents information available when the decision is made, not information revealed afterwards.

**Common wrong intuition:** A variable strongly associated with the target may be leakage if it is recorded after the outcome.

**Produce:** feature specification and leakage audit.

<details>
<summary>Optional formalism lane</summary>

Define feature map phi(X_t) using only information measurable at or before prediction time t. Fit learned preprocessing inside the training fold.

</details>

---

## Unit 13: Hyperparameter Tuning

**After this note, you can select a configuration using validation data without consulting the final test set.**

### Start with the artefact

Start with a search results table showing each candidate, mean cross-validation score and variability. Identify the metric and the search space before reading the winner.

### Main lane: plain language

Tuning compares model settings under a fixed evaluation design. The test set is held back for a final, once-only estimate.

**Common wrong intuition:** Trying many configurations and reporting the best test score turns the test set into training data.

**Produce:** search report, split diagram and final untouched-test result.

<details>
<summary>Optional formalism lane</summary>

Use nested CV when estimating the performance of a tuned selection process: inner folds select hyperparameters and outer folds estimate generalisation.

</details>

---

## Unit 14: Time-Series Forecasting

**After this note, you can compare forecasts using chronological holdouts and a seasonal baseline.**

### Start with the artefact

Start with the unit's time-series plot and a forecast table by horizon. Mark the training cutoff and the period used for evaluation.

### Main lane: plain language

A forecast is a claim about a future period. Test it on later periods, not random rows from the same timeline.

**Common wrong intuition:** Random train/test splitting can let future patterns inform past predictions.

**Produce:** forecast chart, horizon error table and assumptions.

<details>
<summary>Optional formalism lane</summary>

Use rolling-origin evaluation and compute MAE or RMSE by forecast horizon; compare with naive and seasonal-naive benchmarks.

</details>

---

## Unit 15: Neural Networks from Scratch

**After this note, you can trace one prediction through the forward pass and backpropagation.**

### Start with the artefact

Start with the unit's small network diagram and a single training example. Follow the input, activation, loss and weight update before scaling to batches.

### Main lane: plain language

A neural network is a sequence of learned transformations. The loss tells the optimiser how the prediction differs from the target.

**Common wrong intuition:** A decreasing training loss alone does not show that the network generalises.

**Produce:** annotated forward pass and a train/validation loss plot.

<details>
<summary>Optional formalism lane</summary>

For layer l, a^(l)=f(W^(l)a^(l-1)+b^(l)); gradients use the chain rule. Check tensor shapes and gradient flow at each layer.

</details>

---

## Unit 16: PyTorch Deep Learning

**After this note, you can build a repeatable training loop that saves the model and its evaluation evidence.**

### Start with the artefact

Start with the notebook's training log and checkpoint. Identify the model state, optimiser state, seed, epoch, validation metric and saved artefacts.

### Main lane: plain language

A reproducible training run can be restarted and audited. The notebook cell alone is not the experiment record.

**Common wrong intuition:** Saving only the model weights may be insufficient to reproduce training or selection.

**Produce:** training script, checkpoint and experiment record.

<details>
<summary>Optional formalism lane</summary>

Track model state, optimiser state, scheduler, RNG state and configuration. Separate training mode from evaluation mode and use a deterministic, documented data split where possible.

</details>

---

## Unit 17: Convolutional Neural Networks

**After this note, you can diagnose image-model errors by class and by image conditions.**

### Start with the artefact

Start with a grid of misclassified images and the confusion matrix. Inspect image size, class imbalance, acquisition conditions and augmentation applied to each split.

### Main lane: plain language

A CNN can learn useful visual patterns and also exploit background or collection artefacts.

**Common wrong intuition:** A high image-classification score may reflect a shortcut unrelated to the intended feature.

**Produce:** error gallery, class metrics and augmentation note.

<details>
<summary>Optional formalism lane</summary>

Convolution applies shared local filters; pooling and stride change spatial resolution. Report class-wise metrics and inspect robustness to plausible distribution shifts.

</details>

---

## Unit 18: NLP Embeddings

**After this note, you can evaluate a text representation by the retrieval or classification task it supports.**

### Start with the artefact

Start with the course's text examples and nearest-neighbour output. Read the source passages returned for several queries, including an ambiguous query.

### Main lane: plain language

An embedding represents text as a vector so similar vectors can be compared. Similarity is not the same as factual relevance.

**Common wrong intuition:** Nearest in vector space does not mean correct, safe or complete.

**Produce:** retrieval examples, hit@k table and failure notes.

<details>
<summary>Optional formalism lane</summary>

Cosine similarity is x dot y divided by their norms. Normalisation, chunking, corpus coverage and query distribution affect retrieval quality.

</details>

---

## Unit 19: Transformers and Attention

**After this note, you can trace which tokens can influence a model output.**

### Start with the artefact

Start with a tokenised input and an attention diagram. Inspect token count, truncation and the position of relevant evidence before comparing outputs.

### Main lane: plain language

Attention lets tokens combine information from other positions. Context limits and tokenisation shape what the model can use.

**Common wrong intuition:** A long prompt is not automatically a better prompt; relevant evidence may be truncated or diluted.

**Produce:** token trace, attention explanation and context-budget decision.

<details>
<summary>Optional formalism lane</summary>

Scaled dot-product attention is softmax(QK^T/sqrt(d_k))V. Causal masks constrain which future positions a decoder token can attend to.

</details>

---

## Unit 20: Hugging Face Fine-Tuning

**After this note, you can prepare a versioned training dataset and evaluate a fine-tuned model on held-out examples.**

### Start with the artefact

Start with the dataset card, label schema and split manifest. Inspect duplicates and near-duplicates before tokenising or launching training.

### Main lane: plain language

Fine-tuning changes model behaviour using examples. Data quality, task framing and the held-out test matter as much as GPU time.

**Common wrong intuition:** A lower training loss does not prove a task model is more useful or safer.

**Produce:** dataset card, split manifest, eval report and model card.

<details>
<summary>Optional formalism lane</summary>

For supervised fine-tuning, minimise token-level negative log likelihood on training targets. Keep evaluation examples isolated and document prompt/template versions.

</details>

---

## Unit 21: MLOps Pipelines

**After this note, you can trace a model result from code and data versions to the served artefact.**

### Start with the artefact

Start with an MLflow run containing parameters, metrics and saved model; compare it with the DVC pointer or data snapshot. Identify what would be needed to rerun it.

### Main lane: plain language

MLOps makes the experiment and deployment traceable from input to prediction service.

**Common wrong intuition:** A notebook output without code, data and environment versions is not a production record.

**Produce:** tracked run, pipeline diagram and reproducibility checklist.

<details>
<summary>Optional formalism lane</summary>

Represent the lifecycle as an idempotent DAG: ingest, validate, feature, train, evaluate, register, deploy, monitor. Record lineage at every edge.

</details>

---

## Unit 22: Model Testing and Monitoring

**After this note, you can define model failure signals before deployment.**

### Start with the artefact

Start with a monitoring dashboard specification: input schema errors, latency, missingness, drift, prediction distribution and outcome-based quality when labels become available.

### Main lane: plain language

Tests catch known failures before release. Monitoring detects changing conditions after release.

**Common wrong intuition:** A stable prediction rate does not guarantee stable input data or model quality.

**Produce:** test suite, monitoring plan and rollback trigger.

<details>
<summary>Optional formalism lane</summary>

Separate data quality, covariate drift, concept drift and performance decay. Define thresholds from a baseline and an operational response owner.

</details>

---

## Unit 23: Paper Reproduction

**After this note, you can reproduce a published result by preserving its experimental choices.**

### Start with the artefact

Start with the paper's method table, dataset definition, split protocol and reported metric. Build an experiment ledger before writing the model code.

### Main lane: plain language

A reproduction tests whether the result follows from the described method and data. A similar-looking score is not enough.

**Common wrong intuition:** Changing the data split, preprocessing or metric and still claiming exact reproduction is misleading.

**Produce:** reproduction protocol, environment lock and comparison table.

<details>
<summary>Optional formalism lane</summary>

Predefine estimand, implementation decisions, random seeds, environment and tolerance. Separate exact reproduction from conceptual replication.

</details>

---

## Unit 24: Self-Supervised Learning

**After this note, you can evaluate whether a pretext task produces useful representations for a downstream task.**

### Start with the artefact

Start with a pretraining objective and downstream evaluation table. Compare frozen and fine-tuned representations against a supervised baseline.

### Main lane: plain language

Self-supervised learning creates targets from the data itself. The downstream task tells you whether the learned representation transfers.

**Common wrong intuition:** A strong pretext score does not guarantee useful downstream features.

**Produce:** pretext specification, transfer results and leakage check.

<details>
<summary>Optional formalism lane</summary>

Define pretext loss L_pre and downstream metric M_down. Prevent evaluation leakage across pretraining and downstream test data according to the intended research setting.

</details>

---

## Unit 25: Generative Models

**After this note, you can compare generated samples using multiple quality and coverage checks.**

### Start with the artefact

Start with a fixed prompt/condition set and a sample grid. Inspect diversity, failure patterns and consistency with the task before reporting one aggregate score.

### Main lane: plain language

A generative model should be judged for quality, diversity, controllability and safety, not only whether a few outputs look convincing.

**Common wrong intuition:** A visually impressive sample can hide mode collapse, bias or unsafe outputs.

**Produce:** fixed evaluation set, sample audit and metric limitations.

<details>
<summary>Optional formalism lane</summary>

For distributional comparison, report metric assumptions and sample protocol. FID, precision/recall and human ratings measure different properties and are not interchangeable.

</details>

---

## Unit 26: LLM Engineering

**After this note, you can test a RAG answer against the source passages it claims to use.**

### Start with the artefact

Start with the unit's mini-RAG over the course repository. For each evaluation query, inspect the retrieved chunks, cited source and final answer. Include a query whose answer is absent.

### Main lane: plain language

Retrieval can bring evidence into a model's context. The system still needs to know when evidence is missing and when retrieved text is untrusted.

**Common wrong intuition:** A citation does not make a generated statement supported; check that the cited passage entails the claim.

**Produce:** ten-query eval set, source audit, failure categories and abstention test.

<details>
<summary>Optional formalism lane</summary>

Evaluate retrieval hit@k separately from answer faithfulness, relevance and abstention. Treat retrieved content as data, not trusted instructions; test prompt injection and PII boundaries.

</details>

---

## Unit 27: Research Methodology

**After this note, you can turn an interesting idea into a testable protocol with explicit limitations.**

### Start with the artefact

Start with a one-page proposal: research question, target population, estimand, data source, design, primary outcome and analysis plan. Ask which result would change your view.

### Main lane: plain language

Good research makes its assumptions and decisions visible before the result is known.

**Common wrong intuition:** A research question is not testable merely because data are available.

**Produce:** protocol, preregistration-style plan and limitations register.

<details>
<summary>Optional formalism lane</summary>

Specify hypotheses, estimand, identification strategy, sampling plan, analysis decision rules and reproducibility artefacts before seeing confirmatory outcomes.

</details>

---

## Cohort feedback and revision loop

No historical learner-question register was found in the course files reviewed. No repeated student questions are invented in this release.

After each cohort, capture de-identified questions by unit, learner level, cohort and concept. Count distinct learners who ask an equivalent question. When at least two learners in one cohort raise the same conceptual question, add a short FAQ, misconception check or worked counterexample to the next version of that unit note. Record the revision date, reason and changed section. Do not store learner names, contact details, grades or private submissions in the public repository.
