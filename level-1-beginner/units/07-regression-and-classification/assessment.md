# Unit 07 , Assessment

## Knowledge quiz

1. Supervised learning requires:
   - A) Only unlabeled features X
   - B) Pairs of features X and labels y
   - C) A reward signal
   - D) Cluster assignments

2. Ordinary least squares minimizes:
   - A) Mean absolute error
   - B) Binary cross-entropy
   - C) Mean squared error
   - D) Hinge loss

3. The sigmoid function maps any real number to:
   - A) The interval (0, 1)
   - B) The interval (-1, 1)
   - C) (0, infinity)
   - D) [-1, 1]

4. Logistic regression is trained by minimizing:
   - A) Mean squared error
   - B) Hinge loss
   - C) Mean absolute error
   - D) Log-loss (binary cross-entropy)

5. Ridge regression adds a penalty proportional to the:
   - A) L1 norm of w
   - B) L2 norm of w
   - C) L0 count of nonzero coefficients
   - D) No penalty

6. The practical effect of Lasso regularization is that it:
   - A) Shrinks coefficients but keeps all nonzero
   - B) Can drive coefficients exactly to zero, selecting features
   - C) Adds new features
   - D) Standardizes the features

7. k-NN needs feature scaling because:
   - A) Trees require it
   - B) Otherwise distances are dominated by large-scale features
   - C) It reduces memory usage
   - D) It speeds up plotting

8. The purpose of a train/test split is:
   - A) An honest estimate of performance on unseen data
   - B) Faster training
   - C) A larger effective dataset
   - D) Removing outliers

9. Putting StandardScaler inside a Pipeline mainly prevents:
   - A) Data leakage from test folds into scaling statistics
   - B) Overfitting the model
   - C) Multicollinearity
   - D) Class imbalance

10. One-vs-Rest handles multiclass problems by:
    - A) Training one binary classifier per class
    - B) Clustering the classes first
    - C) Applying PCA to the labels
    - D) Sorting the labels

## Practical tasks

**Task 1 , regression report.** Fit LinearRegression and Ridge(alpha=10) on the diabetes dataset (test_size 0.25, seed 42) inside scaled Pipelines. Expected output: two lines with test R2 and RMSE for each model, and test R2 noticeably below train R2 (generalization gap).

**Task 2 , threshold trade-off.** Fit LogisticRegression on breast cancer (malignant = positive) and print precision and recall at thresholds 0.2, 0.5, 0.8. Expected output: recall decreases and precision generally increases as the threshold rises.

**Task 3 , kNN sanity check.** Run k-NN with k = 1, 5, 15 in a scaled Pipeline on breast cancer. Expected output: three accuracies in the 0.90-0.97 range, with small k fitting harder than large k.

## Answer key

1. B , Supervised learning learns a mapping from X to given labels y.
2. C , OLS is exactly the minimizer of mean squared error.
3. A , The sigmoid's range is (0, 1), making outputs readable as probabilities.
4. D , The proper loss for logistic regression is log-loss / cross-entropy.
5. B , Ridge penalizes the L2 norm, shrinking coefficients smoothly.
6. B , The L1 penalty has corners at zero, so Lasso produces exact zeros.
7. B , Euclidean distance is dominated by features with large scales.
8. A , Held-out data gives an unbiased view of generalization.
9. A , Scaler statistics computed on all data leak test information into training.
10. A , One-vs-Rest trains one binary classifier per class against the rest.

## Grading rubric

| Criterion | Points |
| --- | --- |
| Knowledge quiz (10 questions x 4) | 40 |
| Practical task 1 | 15 |
| Practical task 2 | 15 |
| Practical task 3 | 15 |
| Code quality (Pipelines used, seeds set, clear reports) | 15 |
| **Total** | **100** |

Pass threshold: **70 / 100**.
