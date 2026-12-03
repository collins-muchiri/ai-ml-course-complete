# Unit 07 — Regression & Classification

**Level 1 · Unit 07 · Est. 10 h · Prerequisites: Unit 06**

## Overview

This is where the course turns predictive. You set up the supervised learning problem (features X, target y, a loss), train linear regression via its closed form and gradient descent, then regularize it with Ridge and Lasso. On the classification side you meet logistic regression with its sigmoid and log-loss, the k-nearest-neighbors baseline, and the sklearn estimator API that makes all of them interchangeable: fit / predict / score, wrapped in Pipelines with StandardScaler so scaling never leaks. The unit closes with multiclass strategies and the train/test discipline that every honest evaluation depends on.

## Learning objectives

- Frame supervised learning as minimizing a loss over (X, y) pairs with a train/test split
- Derive and apply the OLS closed form, and sketch how gradient descent minimizes MSE
- Fit logistic regression, explain the sigmoid and log-loss, and tune the decision threshold
- Explain Ridge (L2) and Lasso (L1) regularization and their effect on coefficients
- Train k-NN and explain why it requires feature scaling
- Use the sklearn estimator API (fit/predict/score) and Pipelines with StandardScaler
- Apply multiclass strategies such as one-vs-rest and multinomial logistic regression

## Theory

Supervised learning: given training pairs `(X, y)`, choose a model `f(X; w)` and a loss, and find the `w` that minimizes average loss on the training data — then judge it on held-out data it has never seen. Train/test split discipline exists precisely because performance measured on training data is optimistic.

Linear regression minimizes MSE:

```text
MSE(w)  = (1/n) * sum( (y_i - x_i . w)^2 )
closed form:  w = (X^T X)^(-1) X^T y        # OLS, via np.linalg.lstsq
gradient step: w <- w - lr * X^T (Xw - y)   # gradient descent sketch
```

Logistic regression squashes a linear score through the sigmoid `sigma(z) = 1 / (1 + e^-z)` to produce a probability and trains by minimizing log-loss (binary cross-entropy). The decision boundary is `sigma(x.w) = 0.5`; moving the threshold trades precision for recall. Regularization fights overfitting: Ridge adds `alpha * ||w||_2^2` (shrinks all coefficients, keeps all features) and Lasso adds `alpha * ||w||_1` (can drive coefficients exactly to zero, doing feature selection). k-NN is a nonparametric baseline — vote among the k nearest training points — and it is useless without scaling because large-scale features dominate Euclidean distance. The sklearn API unifies everything: `model.fit(X_train, y_train)`, `model.predict(X_test)`, `model.score(...)`, and `Pipeline(StandardScaler(), model)` makes scaling part of the estimator so it is fitted on training folds only. For multiclass problems, one-vs-rest fits one binary classifier per class, while multinomial logistic regression handles all classes jointly with softmax.

## Lab walkthrough

1. **Setup and baseline regression** — load the bundled diabetes dataset, split, fit LinearRegression, and print train/test R2 plus RMSE.
2. **OLS two ways** — closed-form coefficients via `np.linalg.lstsq` on standardized features, matched against sklearn; then a tiny gradient descent on one feature with the MSE printed every 750 steps.
3. **Regularization** — compare LinearRegression vs Ridge (alpha 1 and 10) inside Pipelines; inspect coefficient shrinkage.
4. **Logistic regression** — breast cancer with malignant as the positive class; accuracy, confusion matrix, and a precision/recall table across thresholds 0.2/0.5/0.8.
5. **k-NN and multiclass** — k-NN in a scaled Pipeline for k = 1, 5, 15; iris with multinomial logistic regression.
6. **Wrap-up** — recap the estimator API and threshold thinking.

## Tools

| Tool | Why it is used here |
| --- | --- |
| scikit-learn | Estimators, Pipelines, train_test_split, bundled datasets |
| numpy (lstsq, seed 42) | Closed-form OLS and reproducibility |
| sklearn.metrics | R2, MSE/RMSE, accuracy, confusion matrix |
| Jupyter Notebook | Step-by-step model iteration |

## Video lessons

| Lesson | Channel | Link / how to find |
| --- | --- | --- |
| Machine Learning for Everybody - Full Course | freeCodeCamp | https://www.youtube.com/watch?v=i_LwzRVP7bg |
| Linear regression | StatQuest | https://www.youtube.com/watch?v=7ArmBVF2dCs |
| Logistic regression | StatQuest | https://www.youtube.com/watch?v=yIYKR4sgzI8 |
| Ridge | StatQuest | https://www.youtube.com/watch?v=Q81RR3yKn30 |
| Lasso | StatQuest | https://www.youtube.com/watch?v=GCvWD-QtLsc |

## Exercises

1. **Lasso joins the lineup** — Extend the regularization comparison: fit Lasso on the diabetes data with alphas 0.01, 0.1, and 1.0 inside the same standardized Pipeline, count how many coefficients each alpha drives to exactly zero, and compare test R2 against LinearRegression and Ridge. State which alpha you would ship and why.
2. **Threshold for the clinic** — For the breast-cancer logistic model, scan thresholds from 0.05 to 0.95 and find the lowest one that keeps recall for malignant tumors at 0.95 or above, reporting its precision cost versus the 0.5 default. Justify the choice in terms of the relative cost of a missed cancer and a false alarm.
3. **Break k-NN on purpose** — Refit the lab's k-NN (k = 5) on breast cancer twice: once inside the StandardScaler Pipeline and once on raw features. Report the test-accuracy gap, inspect the feature ranges to identify which ones dominate the Euclidean distance, and tie the result to the scaling warning in the theory.

Revisit [assessment.md](assessment.md) after attempting each exercise — its answer key shows the reasoning pattern expected.

## Project

Train **two mini-models**: regression on California Housing (`fetch_california_housing`, which downloads on first use) and classification on the bundled breast cancer data — each inside a Pipeline, each compared against a trivial baseline, each reported honestly on train vs test. Full specification and rubric: [project/README.md](project/README.md).

## Assessment

Check your understanding with a 10-question knowledge quiz and three practical coding tasks; target 70/100. See [assessment.md](assessment.md).

## Files in this unit

- [README.md](README.md) — this file
- [07-regression-and-classification.ipynb](07-regression-and-classification.ipynb) — lab (offline; sklearn bundled datasets)
- [assessment.md](assessment.md) — quiz, practicals, and grading rubric
- [project/README.md](project/README.md) — Two mini-models specification

## Further reading

- scikit-learn user guide: https://scikit-learn.org/stable/user_guide.html
- Linear models chapter: https://scikit-learn.org/stable/modules/linear_model.html
- Pipelines and composite estimators: https://scikit-learn.org/stable/modules/compose.html
- NumPy documentation: https://numpy.org/doc/
