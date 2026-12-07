# Smart Data Analytics Dashboard

A beginner-friendly, portfolio-ready data analysis web application built with Python, Streamlit, Pandas, NumPy, and Plotly.

## Features

- Upload CSV and Excel files
- Included sample sales dataset
- Dataset overview: rows, columns, missing cells, duplicates
- Data preview, column types, unique values, and descriptive statistics
- Search records and inspect value frequencies
- Interactive bar, line, scatter, histogram, and box charts
- Correlation heatmap for numeric columns
- Optional duplicate removal and missing-value filling
- Download cleaned data as CSV
- Download a text analysis report

## 1. Requirements

- Python 3.10 or newer
- Visual Studio Code (recommended)
- Internet connection for installing packages

## 2. Open the project

Extract the ZIP file. In VS Code, choose **File → Open Folder** and select `smart-data-analytics-dashboard`.

## 3. Create a virtual environment

Open the VS Code terminal (**Terminal → New Terminal**) and run:

### Windows
```powershell
py -m venv .venv
.venv\Scripts\activate
```

If PowerShell blocks activation, use Command Prompt in VS Code and run:
```bat
.venv\Scripts\activate.bat
```

## 4. Install packages

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## 5. Run the application

```bash
python -m streamlit run app.py
```

Streamlit will show a local address, usually `http://localhost:8501`. Open it in your browser.

## 6. Try the app

- Start with the included sample sales dataset.
- Upload your own `.csv`, `.xlsx`, or `.xls` file.
- Explore the Overview, Explore data, Visualizations, Data cleaning, and Report tabs.
- Download a cleaned CSV or analysis report.

## 7. Publish on GitHub

1. Create a new GitHub repository named `smart-data-analytics-dashboard`.
2. Keep it **Public** if you want recruiters and classmates to view it.
3. In VS Code, open the project folder and terminal.
4. Run:

```bash
git init
git add .
git commit -m "Build Smart Data Analytics Dashboard"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/smart-data-analytics-dashboard.git
git push -u origin main
```

Replace `YOUR-USERNAME` with your GitHub username. If Git asks you to sign in, complete GitHub's browser authentication.

## 8. Deploy the live app with Streamlit Community Cloud

1. Push the project to GitHub first.
2. Sign in to Streamlit Community Cloud using your GitHub account.
3. Choose **Create app** and select this repository.
4. Set the branch to `main` and the main file path to `app.py`.
5. Deploy. Your app will receive a shareable web address.

Check the current Streamlit Community Cloud instructions if its interface changes.

## Suggested GitHub description

A Python-powered interactive data analytics dashboard that supports CSV/Excel uploads, exploratory data analysis, interactive visualizations, data cleaning, and downloadable reports.

## Suggested LinkedIn project description

**Smart Data Analytics Dashboard | Python | Streamlit | Pandas | Plotly**

Developed an interactive data analysis web application that allows users to upload CSV and Excel datasets, explore data quality, calculate descriptive statistics, create interactive visualizations, inspect correlations, clean missing and duplicate values, and download analysis results. Built using Python, Streamlit, Pandas, NumPy, and Plotly.

## Project structure

```text
smart-data-analytics-dashboard/
├── app.py
├── sample_sales_data.csv
├── requirements.txt
├── README.md
├── .gitignore
└── LICENSE
```

## Important note

Use sample or non-confidential datasets when demonstrating the public application. This project is an educational portfolio project; test it with your own files before presenting it.
