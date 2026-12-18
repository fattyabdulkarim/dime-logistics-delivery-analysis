
# Dime Logistics – Intercity Transit Time and On-Time Delivery Analysis

## 1. Project Overview

Dime Logistics is a courier operation moving shipments between 10 hubs across Canada.

This project investigates the decline in on-time delivery performance, which fell from approximately 86% in Q1 to 73% in Q3 2026.

The objective was to analyse historical shipment data, understand delivery-performance patterns and develop a predictive model capable of identifying shipments at risk of late delivery.

The project focuses on using data-driven insights to help operations teams identify potential delivery delays earlier and make better-informed decisions.

**Project status:** Predictive modelling proof of concept. Further validation and stakeholder approval are required before operational deployment.

---

## 2. Business Problem

The business experienced a decline in on-time delivery performance.

Late deliveries can affect customer satisfaction, operational efficiency and delivery costs.

The project aimed to investigate:

- What patterns are associated with late deliveries?
- Which shipment and route characteristics are useful for predicting delivery delays?
- Can machine learning identify shipments at risk of arriving late?
- How accurately can the model identify late deliveries?
- What improvements are required before the model can be used operationally?

---

## 3. Project Objectives

The main objectives were to:

1. Review historical shipment and delivery-performance data.
2. Examine monthly delivery trends.
3. Define a consistent late-delivery prediction target.
4. Identify suitable predictive features.
5. Develop a baseline Logistic Regression model.
6. Evaluate model performance using an appropriate test dataset.
7. Compare the model against a Dummy Classifier benchmark.
8. Investigate model performance across carriers and time periods.
9. Generate shipment-level delivery-risk scores.
10. Identify limitations and recommend improvements.

---

## 4. Data Sources

The project used multiple datasets containing shipment information, operational events and supporting reference data.

| Dataset | Purpose |
|---|---|
| Shipments.csv | Main shipment records, promised delivery information and delivery outcomes. |
| Scan_Events.csv | Shipment movement history and operational milestones. |
| Lane_Master.csv | Route and lane reference information. |
| Hub_Master.csv | Information about origin and destination hubs. |
| Carrier_Master.csv | Carrier reference information. |
| Driver_Master.csv | Driver reference information. |
| Customer_Master.csv | Customer reference information. |
| Weather_Daily.csv | Daily weather information for operational analysis. |
| Hub_Staffing_Weekly.csv | Weekly hub staffing information. |
| Delay_Log.csv | Recorded shipment delay reasons. |

### Dataset Overview

The original data contained:

- 9,029 shipment records.
- 53,130 scan-event records.

The prepared analytical workbook contained:

- 9,004 shipment records.
- 52,950 scan-event records.

The wider team completed the upstream data-cleaning process, including duplicate removal and preparation of the analytical datasets.

---

## 5. Exploratory Data Analysis and Delivery Performance

The initial analysis focused on understanding delivery outcomes and identifying the scale of the late-delivery problem.

The eligible completed-delivery dataset contained 8,610 shipments.

| Delivery outcome | Shipments | Percentage |
|---|---:|---:|
| On-time deliveries | 7,072 | 82.14% |
| Late deliveries | 1,538 | 17.86% |
| Total | 8,610 | 100% |

Monthly delivery-performance analysis was also reviewed to understand how late-delivery patterns changed over time.

This analysis provided the foundation for defining the predictive-modelling problem.

---

## 6. Defining the Prediction Target

The model was developed as a binary classification problem.

The target variable was `Late_Delivery`.

- `1` = Late delivery.
- `0` = On-time delivery.

The working evaluation rule defined a delivery as late when the completed delivery occurred after 18:00 on the promised date.

Deliveries completed by 18:00 were classified as on time.

Only completed shipments with valid promised dates and delivery timestamps were included in the labelled modelling dataset.

Cancelled, returned-to-sender and in-transit shipments were excluded.

### Prediction Timing

The KAN-43 model evaluation used **Departed Origin Hub** as its working prediction point.

However, the final operational prediction point remains subject to stakeholder confirmation.

This distinction is important because a predictive model should only use information available at the time the prediction is intended to be made.

---

## 7. Feature Selection

Eleven features were selected for the baseline model.

| Feature | Description |
|---|---|
| Lane_ID | Shipment route or lane. |
| Origin_Hub_ID | Starting hub. |
| Destination_Hub_ID | Destination hub. |
| Service_Level | Selected delivery service. |
| Carrier_ID | Assigned delivery carrier. |
| Weight_kg | Shipment weight. |
| Parcel_Count | Number of parcels. |
| Promised_Transit_Days | Planned transit duration. |
| Pickup_Hour | Hour of shipment pickup. |
| Departure_Hour | Hour of shipment departure. |
| Departure_DayOfWeek | Day of the week of departure. |

Post-delivery information such as `Delivery_DateTime`, `Delivery_Status`, `Delivery_Deadline` and `Late_Delivery` was excluded from the predictor variables to reduce data leakage.

The availability of all features at the final agreed prediction point still needs to be confirmed, particularly `Carrier_ID`.

---

## 8. Model Development – Logistic Regression

A Logistic Regression classifier was developed as the baseline predictive model.

The model was selected because it provides a straightforward and interpretable starting point for a binary classification problem.

### Data Preprocessing

The modelling pipeline included:

- OneHotEncoder for categorical variables.
- StandardScaler for numerical variables.
- `class_weight='balanced'` to account for the difference between on-time and late-delivery examples.
- `max_iter=1000` to allow sufficient model convergence.
- `random_state=42` for reproducibility.

The model learned patterns from historical shipment information and generated predictions for the held-out test dataset.

A Dummy Classifier was also developed to provide a baseline comparison.

---

## 9. Model Testing and Evaluation

A chronological train/test split was used.

Earlier shipment records were used for training, while later records were reserved for testing.

| Dataset | Shipments | On time | Late | Late percentage |
|---|---:|---:|---:|---:|
| Training | 6,868 | 5,726 | 1,142 | 16.63% |
| Testing | 1,718 | 1,326 | 392 | 22.82% |

The test dataset contained a higher proportion of late deliveries than the training dataset.

This indicates a change in the distribution of delivery outcomes over time and highlights the importance of ongoing model monitoring.

### Logistic Regression Results

| Evaluation metric | Result |
|---|---:|
| Accuracy | 81.0% |
| Late Precision | 56.3% |
| Late Recall | 81.4% |
| Late F1-score | 66.5% |
| ROC-AUC | 89.3% |
| PR-AUC | 69.6% |
| Brier Score | 0.1266 |

### Confusion Matrix Results

The model produced the following results:

- 1,078 on-time shipments correctly identified.
- 319 late shipments correctly identified.
- 248 false-positive late alerts.
- 73 actual late shipments missed.

The model successfully identified 319 of the 392 shipments that were actually late.

This represents a late-delivery recall of 81.4%.

---

## 10. Comparison with the Dummy Classifier

The Dummy Classifier was used as a benchmark to determine whether Logistic Regression provided meaningful predictive value.

| Model | Accuracy | Late Precision | Late Recall | Late F1-score |
|---|---:|---:|---:|---:|
| Logistic Regression | 81.0% | 56.3% | 81.4% | 66.5% |
| Dummy Classifier | 77.2% | 0.0% | 0.0% | 0.0% |

Logistic Regression improved accuracy by approximately 3.8 percentage points.

Unlike the Dummy Classifier, Logistic Regression successfully identified late shipments.

This demonstrates that the trained model provided useful predictive information beyond the simple benchmark.

---

## 11. Model Evaluation Visualisations

Five visualisations were produced to assess model performance.

### 1. Confusion Matrix

Shows the number of correct and incorrect predictions.

It highlights correctly identified late shipments, false alerts and late shipments missed by the model.

### 2. ROC Curve

Evaluates how well the model distinguishes late deliveries from on-time deliveries across different classification thresholds.

The ROC-AUC score of 89.3% indicates good ranking ability on the test dataset.

### 3. Precision–Recall Curve

Shows the relationship between precision and recall.

It helps explain the trade-off between identifying more late shipments and reducing false alerts.

### 4. Feature Importance

Permutation feature importance was used to examine the contribution of individual features to model performance.

The most influential features were:

- Lane_ID
- Promised_Transit_Days
- Origin_Hub_ID
- Destination_Hub_ID
- Service_Level

These results show which variables were useful to the model in this evaluation. They do not establish that these factors cause delivery delays.

### 5. Calibration Curve

The calibration curve compares predicted probabilities with observed late-delivery rates.

The Brier Score was 0.1266.

Some probability groups suggest that the model may overestimate late-delivery risk. Further calibration work is required before treating the probabilities as reliable operational risk estimates.

---

## 12. Carrier Performance Analysis

Model performance was also reviewed across the six carriers.

| Carrier | Test shipments | Actual late rate | Late Precision | Late Recall | Late F1 |
|---|---:|---:|---:|---:|---:|
| CR01 | 407 | 20.6% | 51.5% | 82.1% | 63.3% |
| CR02 | 223 | 29.6% | 64.7% | 83.3% | 72.8% |
| CR03 | 168 | 20.8% | 51.1% | 68.6% | 58.5% |
| CR04 | 326 | 25.8% | 54.2% | 84.5% | 66.0% |
| CR05 | 202 | 18.8% | 55.4% | 81.6% | 66.0% |
| CR06 | 392 | 21.7% | 60.5% | 81.2% | 69.3% |

The carrier-level F1-scores ranged from 58.5% to 72.8%.

These differences require further investigation and should not automatically be interpreted as evidence of unfairness or carrier responsibility.

---

## 13. Model Limitations and Recommendations

Although the model demonstrated promising results, several areas require further attention.

1. **Prediction timing:** The final operational prediction point must be agreed with stakeholders.
2. **Feature availability:** All model inputs must be confirmed as available at prediction time, particularly Carrier_ID.
3. **False positives:** The model generated 248 false-positive alerts.
4. **Missed deliveries:** The model failed to identify 73 actual late shipments.
5. **Calibration:** Predicted probabilities require further review and possible recalibration.
6. **Model stability:** Performance should be monitored across months and carriers.
7. **Preprocessing:** Missing-value imputation should be fitted using training data only in the next modelling iteration.
8. **Operational approval:** Alert thresholds and formal acceptance criteria must be agreed before deployment.

The current model should be treated as a proof of concept rather than a production-ready system.

---

## 14. Shipment Risk Scores

A shipment-level risk-score dataset was generated for the 1,718 test shipments.

The output contains:

- `Shipment_ID`
- `Predicted_Late_Probability`
- `Predicted_Late`
- `Actual_Late_Delivery`

The dataset allows predicted delivery risks to be compared with actual delivery outcomes.

It is a test-set evaluation output, not a live operational shipment watchlist.

---

## 15. Tools and Technologies

The project used the following tools and technologies:

- Python
- pandas
- scikit-learn
- Jupyter Notebook
- VS Code
- Git
- GitHub
- Matplotlib
- Seaborn

---

## 16. Conclusion

The project explored how historical shipment information could be used to identify deliveries at risk of arriving late.

The Logistic Regression model achieved 81.0% accuracy and identified 81.4% of actual late deliveries on the held-out test dataset.

It also outperformed the Dummy Classifier benchmark.

The findings demonstrate potential for predictive modelling to support delivery-risk prioritisation. However, false-positive alerts, missed late shipments, calibration concerns and unresolved prediction-timing decisions must be addressed before operational deployment.

Further validation, stakeholder review and controlled testing are recommended.

---

## Repository Structure

```text
dime-logistics-delivery-analysis/
│
├── docs/
│   └── Project documentation and evaluation evidence
│
├── scripts/
│   └── Python scripts and modelling notebooks
│
├── .gitignore
└── README.md
```

**Note:** Raw datasets and generated outputs are excluded from this public repository to avoid exposing project data. Access them through the approved team storage location.
