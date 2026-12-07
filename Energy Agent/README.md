# ⚡ Agentic FacilityOps AI – Energy Agent

## 1. Project Overview

The Energy Agent is a module of the Agentic FacilityOps AI Platform. It monitors building energy consumption, identifies unusual consumption patterns, generates energy-saving recommendations, and forecasts electricity demand.

This prototype uses simulated building data for three buildings (B001, B002, B003).

## 2. Features

- **Energy Consumption Analytics:** Analyzes electricity and water consumption across buildings.
- **Anomaly Detection:** Uses Isolation Forest and contextual threshold-based rules to identify unusual consumption.
- **Energy Recommendations:** Generates suggestions to improve energy efficiency.
- **Energy Forecasting:** Uses a Random Forest Regressor to predict electricity consumption.
- **Interactive Dashboard:** Displays analytics, anomalies, recommendations, and forecasting results using Streamlit.

## 3. Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Streamlit
- Plotly

## 4. Project Structure

```text
Energy Agent/
│
├── app.py
│
├── data/
│   ├── facility_energy_dataset.csv
│   ├── hybrid_anomaly_results.csv
│   ├── energy_recommendations.csv
│   └── energy_forecast_results.csv
│
├── notebooks/
│   └── explore_dataset.py
│
├── src/
│   ├── anomaly_detection.py
│   ├── recommendation_engine.py
│   └── energy_forecasting.py
│
└── README.md
```

## 5. Dataset Information

The prototype uses a simulated dataset containing:

- 3 buildings
- 30 days of hourly observations
- 2,160 total records
- Occupancy and temperature
- Electricity and water consumption
- HVAC and lighting consumption
- Simulated anomaly labels and reasons

## 6. Model Implementation

### Anomaly Detection
Uses Isolation Forest combined with contextual rules to identify unusual electricity, water, HVAC, and lighting consumption patterns.

### Recommendation Engine
Generates rule-based recommendations based on detected anomaly categories.

### Energy Forecasting
Uses Random Forest Regression with time-based features such as hour, day, and day of the week.

## 7. Forecasting Results

| Evaluation Metric | Result |
|---|---:|
| MAE | 1.534 kWh |
| MSE | 3.9995 |
| RMSE | 2.000 kWh |
| R² Score | 0.877 |

The forecasting model was evaluated on 144 held-out records from Building B001.

## 8. Anomaly Detection Results

- Total dataset records: 2,160
- Detected anomaly records: 20
- Injected anomalies: 6
- Injected anomalies detected: 6

The prototype detected all six injected anomalies, but also flagged 14 additional records as anomalies. These results are based on simulated data and are not production validation results.

## 9. Installation and Execution

Install the required libraries:

```bash
pip install pandas numpy scikit-learn matplotlib streamlit plotly
```

Run anomaly detection:

```bash
python src/anomaly_detection.py
```

Run recommendation engine:

```bash
python src/recommendation_engine.py
```

Run energy forecasting:

```bash
python src/energy_forecasting.py
```

Run the dashboard:

```bash
streamlit run app.py
```

## 10. Dashboard Sections

1. Energy Consumption Analytics
2. Anomaly Detection
3. Energy-Saving Recommendations
4. Energy Consumption Forecasting

## 11. Current Limitations

- The dataset contains simulated rather than real IoT data.
- Anomaly detection uses prototype thresholds and requires further validation.
- Recommendations are rule-based.
- Forecasting currently focuses on Building B001 and uses historical time-based features.
- The system displays recommendations but does not automatically control building equipment.

## 12. Future Scope

- Integration with real IoT sensors.
- Support for additional buildings.
- Improved forecasting models.
- Advanced energy optimization.
- Integration with other FacilityOps agents.

---

**Project:** Agentic FacilityOps AI – Energy Agent  
**Module:** Energy Intelligence & Monitoring  
**Status:** Working Prototype
