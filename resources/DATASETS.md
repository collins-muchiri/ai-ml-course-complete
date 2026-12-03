# Free Datasets Used in This Course

Every dataset below is free. Datasets marked **built-in** ship inside the listed library and require no download. Datasets marked **download** need an internet connection (Colab/Kaggle are fine).

| Dataset | Source | Access | Used in |
|---|---|---|---|
| Iris | scikit-learn | built-in (`sklearn.datasets.load_iris`) | 07, 08, 11 |
| Wine | scikit-learn | built-in (`load_wine`) | 11 |
| Breast Cancer Wisconsin | scikit-learn | built-in (`load_breast_cancer`) | 07, 08, 09 |
| Diabetes (regression) | scikit-learn | built-in (`load_diabetes`) | 07 |
| Digits | scikit-learn | built-in (`load_digits`) | 11, 16, 24 |
| California Housing | scikit-learn | built-in (`fetch_california_housing`, downloads ~1 MB) | 07, 12 |
| Tips, Penguins, MPG, Diamonds | seaborn | built-in (`sns.load_dataset(...)`, downloads small CSVs) | 03, 04, 09, 12 |
| MNIST | PyTorch | download via `torchvision.datasets.MNIST` | 16, 17, 24, 25 |
| Fashion-MNIST | PyTorch | download via `torchvision.datasets.FashionMNIST` | 17 |
| CIFAR-10 | PyTorch | download via `torchvision.datasets.CIFAR10` (~170 MB) | 17 |
| IMDB Movie Reviews | Hugging Face | download via `datasets.load_dataset("imdb")` | 18, 20 |
| AG News | Hugging Face | download via `load_dataset("ag_news")` | 18, 20 |
| SST-2 | Hugging Face | download via `load_dataset("glue", "sst2")` | 20 |
| AirPassengers | Rdatasets mirror | download: https://vincentarelbundock.github.io/Rdatasets/csv/datasets/AirPassengers.csv | 14 |
| Sunspots | statsmodels | built-in (`statsmodels.datasets.sunspots.load_pandas()`) | 14 |
| MovieLens 100k | GroupLens | download: https://grouplens.org/datasets/movielens/100k/ | 12, 26 |
| House Prices (Ames-ish) | Kaggle competition | download (free Kaggle account): https://www.kaggle.com/c/house-prices-advanced-regression-techniques | Capstone I |
| Titanic | Kaggle competition | download: https://www.kaggle.com/competitions/titanic | 12, Capstone II |
| UCI ML Repository (general) | UC Irvine | browse: https://archive.ics.uci.edu/ | optional |
| OpenML (general) | OpenML | browse: https://www.openml.org/ | optional |

## Rules

- Never commit dataset files to this repo; `.gitignore` blocks data directories.
- Prefer built-in datasets when they are sufficient - they make notebooks runnable anywhere.
- When a notebook needs a download, say so in the first markdown cell and provide a smaller built-in fallback if possible.
