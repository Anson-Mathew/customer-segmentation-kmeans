# Customer Segmentation Using K-Means Clustering

A machine learning web application that segments customers based on their annual income and spending score using the K-Means clustering algorithm. The application provides customer-level cluster predictions and visual analytics through a Flask-based web interface.

## Project Overview

Customer segmentation helps businesses understand different customer groups and develop more effective marketing strategies.

This project applies **K-Means Clustering**, an unsupervised machine learning algorithm, to group customers based on two behavioural and financial attributes:

- Annual Income
- Spending Score

The trained model is integrated into a Flask web application, where users can enter customer details, receive a cluster prediction, and explore customer distribution through charts.

## Key Features

- **Customer Segmentation:** Groups customers into five clusters using K-Means.
- **Cluster Prediction:** Accepts customer information and predicts the corresponding cluster.
- **Customer Categories:** Displays a descriptive category for the predicted cluster.
- **Gender Distribution:** Visualizes the gender distribution of submitted customer records.
- **Cluster Analysis:** Displays the distribution of submitted customers across the five clusters.
- **Interactive Web Interface:** Provides a simple interface for entering customer details and viewing results.

## Machine Learning Approach

**Algorithm:** K-Means Clustering

**Number of Clusters:** 5

**Features Used for Clustering:**
- Annual Income
- Spending Score

K-Means groups customers according to similarities in these two features. The trained clustering model is saved as a pickle file and loaded by the Flask application for predictions.

The application displays descriptive names for the five cluster IDs:

| Cluster ID | Customer Category |
|---|---|
| 0 | Careless Customer |
| 1 | Careful Customer |
| 2 | Target Customer |
| 3 | Sensible Customer |
| 4 | Standard Customer |

*Note: These category names are descriptive interpretations assigned to the cluster IDs; they are not labels learned by the unsupervised algorithm.*

Age and gender are collected by the application, but the clustering model uses only Annual Income and Spending Score. Gender is used for the gender distribution chart.

## Application Screenshots

![Home Page](screenshots/Homepage.png)

![Prediction Result](screenshots/Customer%20Prediction.png)

![Sex Ratio](screenshots/Sex%20Ratio.png)

![Cluster Analysis](screenshots/Customer%20Analysis.png)

## Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Machine Learning | Scikit-learn |
| Algorithm | K-Means Clustering |
| Data Processing | NumPy, Pandas |
| Data Visualization | Matplotlib, Seaborn |
| Web Framework | Flask |
| Frontend | HTML, CSS, Bootstrap |
| Model Serialization | Pickle |
| Version Control | Git, GitHub |

## Project Structure

```text
Customer-Segmentation/
│
├── app.py
├── model.py
├── mod.pkl
├── requirements.txt
├── real_data.csv
│
├── static/
│   └── images/
│       ├── new_plot.png
│       └── study.png
│
├── templates/
│   ├── index.html
│   ├── after.html
│   ├── piechart.html
│   └── barplot.html
│
└── screenshots/
    ├── home.png
    ├── prediction.png
    ├── sex-ratio.png
    └── cluster-analysis.png
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
```

### 2. Navigate to the Project Directory

```bash
cd Customer-Segmentation
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the Application

```bash
python app.py
```

Open the following URL in your browser:

```text
http://127.0.0.1:5001
```

## How to Use

1. Open the application in your browser.
2. Enter the customer's name, gender, age, annual income, and spending score.
3. Click **Predict** to obtain the customer's cluster assignment.
4. Use **Sex Ratio** to view the gender distribution of submitted records.
5. Use **Analysis** to view the distribution of customers across the five clusters.

## Deployment

The application is structured as a Flask web application and can be deployed using a Python-compatible hosting platform such as Render.

For a Render deployment, the typical configuration is:

- **Build Command:** `pip install -r requirements.txt`
- **Start Command:** `gunicorn app:app`

Deployment is not yet completed.

**Storage consideration:** The application currently stores submitted customer records in a local CSV file. Render's free web services use an ephemeral filesystem, so records written to that file may be lost when the service restarts or is redeployed. This version is intended as a portfolio demonstration rather than a production data-storage solution.

## Future Improvements

- Add persistent database storage for customer records.
- Improve the customer segmentation interface.
- Add more detailed cluster-level insights.
- Implement additional deployment and application monitoring features.

## Disclaimer

This project is developed for educational and portfolio demonstration purposes. The cluster categories are descriptive interpretations of the K-Means output and should not be treated as definitive customer behaviour classifications.