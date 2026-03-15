# Analysis
This repository keeps two exploratory data-science notebooks that walk through foundational EDA and classification work on seaborn’s built-in datasets.

## Repository layout
- `Titanic-Data-Analysis/Titanic.ipynb` – exploratory analysis of the Titanic dataset, including distribution plots, survival breakdowns, and demographic summaries.
- `Iris-Flower-Classifier/Iris.ipynb` – data cleaning plus classification experiments (custom PyTorch model + SVM) on the Iris dataset.

## Titanic data analysis highlights
- Load the `seaborn` Titanic dataset and inspect the schema with `info()`/`describe()`.
- Visualize survival counts, passenger class, gender, and embarkation data with countplots, pie charts, KDEs, and pairplots to illustrate which groups fared better.
- Compare distributions (age, fare) across survived/not-survived cohorts and examine correlations via boxplots, barplots, and cross tabs.

## Iris flower classifier highlights
- Confirm the Iris schema and run EDA: correlation heatmap, KDE plots per species, matrix plots, 3D scatter for the most informative dimensions, and global boxplots.
- Clean the data by removing duplicates/outliers, drop `sepal_width` for modeling, encode species labels, and scale the feature matrix before the train/test split.
- Train a custom neural network (input → 8-unit hidden layer → 3 outputs) in PyTorch for 500 epochs; serialize the best model with `model.pth` and reload it for inference.
- Train a traditional `svm.SVC` (RBF kernel with probability estimates) and evaluate it with accuracy/confusion matrix/ROC metrics from `sklearn`, then persist the classifier and the encoder via `pickle`.

## Setup & reproduction
1. Create and activate a virtual environment (e.g., `python -m venv .venv` / `venv\Scripts\Activate.ps1`).
2. Install the required packages: `pip install pandas seaborn matplotlib numpy scikit-learn torch torchinfo tqdm plotly`.
3. Open either notebook (`jupyter lab` or `jupyter notebook`) and rerun the cells to reproduce the analysis—no external CSVs are needed because both datasets are loaded through `seaborn.load_dataset`.

## Notes
- Model artifacts (`model.pth`, `model.pkl`, `encoder.pkl`) are created inside the Iris notebook; delete them before rerunning if you want a fresh training run.
- Pivoting between the notebooks makes it easy to compare pure EDA (Titanic) to light-weight modeling (Iris).
