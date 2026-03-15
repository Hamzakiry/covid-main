# COVID-19 Global Dashboard

![Project Preview](./Pro5.png)

## Project Overview

This project transforms raw COVID-19 datasets into clean, analysis-ready data and presents them through an interactive dashboard built with **Streamlit** and **Plotly**.

The goal is to explore global COVID-19 trends through data cleaning, preprocessing, and interactive visualizations.

---

## Features

- Data preprocessing and cleaning
- Interactive dashboard with Streamlit
- Country-based filtering
- Time-series visualization
- Global trend exploration
- Plotly charts for better interactivity

---

## Project Preview

### Dashboard Preview
![Dashboard Screenshot](./covid-dashboard-preview.png)

### Data Workflow
![Workflow](./covid-workflow.png)

---

## Technologies Used

- Python
- Pandas
- NumPy
- Streamlit
- Plotly

---

## Project Structure

```bash
covid-19-dashboard
│
├── data
│   ├── countries-aggregated.csv
│   ├── worldwide-aggregate.csv
│   └── other datasets...
│
├── scripts
│   ├── process_us.py
│   ├── process_worldwide.py
│   └── update_datapackage.py
│
├── images
│   ├── covid-dashboard-preview.png
│   └── covid-workflow.png
│
├── app.py
├── requirements.txt
└── README.md