# 📊 Sales Analysis with Python (Kaggle)

This project performs an end-to-end sales data analysis using a real Kaggle dataset.
The dataset is loaded programmatically using `kagglehub`, ensuring full reproducibility
without manual downloads.

## 🚀 Features

- Direct dataset loading from Kaggle
- Data cleaning and preprocessing
- Descriptive statistics
- Data visualization with matplotlib and seaborn
- Sales prediction using linear regression
- Clean, GitHub-ready project structure

## 📂 Dataset

- **Name:** Superstore Sales Dataset
- **Source:** Kaggle
- **Kaggle ID:** vivek468/superstore-dataset-final
- **Access Method:** kagglehub

## 🔧 Installation

```bash
git clone https://github.com/your-username/sales-analysis-python.git
cd sales-analysis-python
pip install -r requirements.txt
```

You must be authenticated with Kaggle for kagglehub to work.
See: https://github.com/Kaggle/kagglehub

## ▶️ Usage
```bash
jupyter notebook notebooks/sales_analysis.ipynb
```
Generated figures will be saved to:
text
reports/figures/

## 📊 Visualizations
Average sales by category
Monthly sales trends
Correlation heatmap

## 🤖 Machine Learning
A Linear Regression model predicts sales using:
Month
Quantity
Discount
Model performance is evaluated using RMSE.

## 📚 Libraries Used
pandas
numpy
matplotlib
seaborn
scikit-learn
kagglehub

## 📝 License
Open-source, for educational and portfolio use.