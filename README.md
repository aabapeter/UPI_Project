# India's Digital Payment Revolution 2027 🇮🇳
### UPI Growth, Financial Risk and Transaction Economics

An end-to-end Data Analytics and Machine Learning project examining India’s Unified Payments Interface (UPI) growth (2023–2026), simulating 2027 Merchant Discount Rate (MDR) policy impacts, and detecting real-time digital payment fraud risks.

---

## 📌 Project Overview
The rapid growth of digital payments has transformed India's financial ecosystem, with the Unified Payments Interface (UPI) emerging as the backbone of retail and merchant transactions. As UPI scales toward 2027, critical questions arise around sustainable revenue models under the Zero-MDR policy, banking infrastructure cost recovery, and rising digital payment fraud.

This project analyzes historical UPI transaction trends (2023–October 2026), models scenario-based 2027 MDR policy simulations across merchant segments, and integrates a Machine Learning fraud classification model into an interactive desktop simulator alongside a multi-page Power BI executive dashboard.

---

## 🎯 Objectives
- Analyze UPI transaction volume, value, average ticket size, and year-on-year growth (2023–2026).
- Examine Peer-to-Peer (P2P) and Peer-to-Merchant (P2M) payment adoption patterns and platform market concentration (PhonePe, Google Pay, Paytm).
- Evaluate regional UPI adoption across Indian states and merchant category dynamics.
- Simulate 2027 MDR policy scenarios (`Conservative`, `Base Case`, `Aggressive`) to estimate banking infrastructure cost recovery and small-merchant exemption impacts.
- Investigate historical domestic payment fraud trends and build a Machine Learning risk scoring model to flag suspicious transactions in real time.
- Deliver an integrated Business Intelligence solution combining Power BI dashboards and a Python Tkinter simulator.

---

## 🛠️ Tools & Technologies
- **Python** — End-to-end data pipeline, statistical analysis, and predictive modeling
- **Pandas & NumPy** — Data cleaning, transformation, and feature engineering
- **Scikit-learn** — Machine Learning fraud classification and model evaluation
- **Matplotlib & Seaborn** — Exploratory data visualization and analytical charts
- **Tkinter** — Interactive desktop simulator for real-time fraud risk and 2027 MDR fee estimation
- **MySQL (MySQL Workbench)** — Relational database schema, data storage, and SQL querying
- **Power BI** — 4-page interactive executive dashboard and scenario modeling
- **Microsoft Excel & CSV** — Structured data preparation and financial simulation tables

---

## 📂 Project Structure
```text
UPI-Ecosystem-Intelligence-2027/
│
├── datasets/
│   ├── Dataset_3_MDR_Policy_Rules_Clean.csv
│   ├── Dataset_5_UPI_Fraud_ML_Clean.csv
│   ├── Dataset_6B_App_Market_Share_Clean.csv
│   ├── Module_05_2027_MDR_Simulation.xlsx
│   ├── MySQL_1_2_UPI_Master_P2P_P2M.csv
│   ├── MySQL_4A_UPI_Fraud_Annual.csv
│   ├── MySQL_4B_RBI_Domestic_Fraud.csv
│   ├── MySQL_6A_State_UPI_Adoption.csv
│   ├── MySQL_Module_05_Macro_MDR.csv
│   ├── MySQL_Module_05_Merchant_Archetypes.csv
│   ├── MySQL_Module_06_Fraud_Drivers.csv
│   └── MySQL_Module_06_MCC_Fraud_Stats.csv
│
├── upi_analysis_pipeline.py
├── upi_prediction_TK.py
├── UPI Dashboard.pbix
├── UPI_Dashboard.pdf
└── README.md
```

### File Description
| File / Folder | Purpose |
| :--- | :--- |
| `upi_analysis_pipeline.py` | End-to-end Python pipeline for data cleaning, EDA, chart generation, and ML fraud model training |
| `upi_prediction_TK.py` | Interactive Tkinter GUI simulator for real-time fraud risk scoring and 2027 UPI MDR fee comparison |
| `UPI Dashboard.pbix` | Complete 4-page interactive Power BI executive dashboard |
| `UPI_Dashboard.pdf` | Exported static PDF version of the final Power BI dashboard |
| `datasets/` | Cleaned CSV and Excel datasets powering the MySQL database, Python pipeline, and Power BI visuals |
| `README.md` | Project documentation, methodology, and key findings |

---

## 📊 Key Areas of Analysis

### 1. Macro UPI Growth & P2P vs. P2M Dynamics
Tracks monthly transaction volume (`74.9K Cr` cumulative scale), transaction value, average ticket size, and the structural shift from Peer-to-Peer transfers toward Peer-to-Merchant retail payments.

### 2. Platform Market Concentration & Regional Adoption
Evaluates market share distribution across leading UPI applications (PhonePe, Google Pay, Paytm) alongside state-level adoption disparities across India.

### 3. 2027 MDR Policy Simulation & Transaction Economics
Models tiered MDR fee structures across merchant categories and transaction thresholds, demonstrating how targeted MDR policies on high-value merchant payments can recover **51.6%** of banking infrastructure costs while keeping **96%** of small-merchant transactions completely zero-MDR.

### 4. Digital Payment Fraud Trends & ML Risk Scoring
Analyzes multi-year RBI domestic payment fraud disclosures alongside a 26,000-transaction labeled dataset to identify behavioral fraud drivers and score transaction risk in real time.

---

## 🔬 Methodology
1. **Data Collection:** Compiled official NPCI product statistics, RBI annual fraud disclosures, and calibrated simulation datasets.
2. **Data Cleaning & Standardization:** Handled missing values, standardized merchant categories, normalized date formats, and validated transaction metrics using Excel and Python.
3. **Database Modeling:** Structured cleaned tables inside a relational **MySQL** database (`upi_ecosystem_db`) for analytical querying and Power BI integration.
4. **Exploratory Data Analysis & Scenario Modeling:** Computed growth rates, market concentration ratios, and 2027 MDR revenue recovery scenarios across merchant archetypes.
5. **Machine Learning & Live Simulation:** Trained a classification model on 26,000 labeled transactions using Scikit-learn and built a Tkinter GUI (`upi_prediction_TK.py`) for interactive fraud and fee prediction.
6. **Business Intelligence Visualization:** Designed a 4-page Power BI dashboard presenting executive KPIs, policy trade-offs, and fraud insights.

---

## 📈 Key Outcomes
- **Sustained P2M Expansion:** Merchant payments represent the primary growth engine of UPI volume, though average ticket sizes continue to decline due to micro-transactions.
- **Balanced 2027 MDR Economics:** Targeted MDR on large merchants recovers **51.6%** of ecosystem infrastructure costs while preserving **96%** zero-MDR exemption for small merchants.
- **Actionable Fraud Intelligence:** Behavioral risk indicators and high-risk Merchant Category Codes (MCCs) significantly improve early fraud detection in real-time transaction screening.
- **Interactive Decision Support:** Delivered both a 4-page Power BI executive dashboard and a live Python Tkinter simulator for policy and risk testing.

---

## ⚠️ Limitations
- 2027 MDR revenue and cost recovery figures represent scenario-based financial projections rather than enacted regulatory mandates.
- Transaction-level fraud modeling relies on calibrated synthetic data due to privacy restrictions on granular banking records, while macro trends reflect official public disclosures.
- App-level and state-level breakdowns are subject to public reporting availability across specific reference periods.

---

## 🚀 Getting Started

### Prerequisites
Install Python 3 and the required libraries:
```bash
pip install pandas numpy matplotlib seaborn scikit-learn mysql-connector-python openpyxl
```

### Clone the Repository
```bash
git clone [https://github.com/aabapeter/UPI-Ecosystem-Intelligence-2027.git](https://github.com/aabapeter/UPI-Ecosystem-Intelligence-2027.git)
```

Navigate to the project directory:
```bash
cd UPI-Ecosystem-Intelligence-2027
```

### Run the Project
Run the analytical and machine learning pipeline:
```bash
python upi_analysis_pipeline.py
```

Launch the interactive Tkinter Fraud & MDR Simulator:
```bash
python upi_prediction_TK.py
```

*(To explore the visual report, open `UPI Dashboard.pbix` in Power BI Desktop or view `UPI_Dashboard.pdf` directly.)*

---

## 📚 Data Sources
- **National Payments Corporation of India (NPCI)** — UPI monthly product statistics, P2P/P2M splits, state-wise adoption, and ecosystem app market share data (2023–October 2026).
- **Reserve Bank of India (RBI)** — Annual reports and domestic digital payment fraud disclosures (FY 2022–23 to FY 2024–25).
- **Calibrated Simulation Datasets** — Synthetic 2027 MDR policy scenario tables and 26,000 labeled transaction records for behavioral fraud modeling.

---

## 👩‍💻 Author
**Aaba Peter**  
Data Analytics Portfolio Project  
GitHub: [@aabapeter](https://github.com/aabapeter)

---

## 📄 License
This project is shared for educational and portfolio demonstration purposes.

⭐ *If you find this project insightful, feel free to explore the repository, dashboard, and simulator!*
