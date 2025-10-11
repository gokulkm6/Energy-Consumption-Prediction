# ⚡ Energy Consumption Prediction

An end-to-end **Streamlit application** for predicting building energy consumption and generating **AI-driven energy optimization suggestions**.  
It integrates **machine learning**, **data visualization**, and **Gmail SMTP (OAuth2)** for email delivery of insights.

---

## 🚀 Key Features

- 🔹 Predict energy consumption using a **Linear Regression model** trained on real-world energy data.  
- 🔹 Input parameters:  
  - Building Type  
  - Square Footage  
  - Number of Occupants  
  - Appliances Count  
  - Average Temperature  
  - Day of Week  
- 🔹 Dynamic energy-saving suggestions generated from model context.  
- 🔹 Send prediction reports and recommendations via **email** (supports both password and OAuth2).  
- 🔹 Streamlit-based **interactive web interface**.  
- 🔹 Modular and production-ready Python structure.

---

## 🧠 Project Architecture

```
energy-consumption-predictor/
│
├── app.py                  # Streamlit app (frontend + backend integration)
├── energy.py               # Model training and persistence
├── best_energy_model.pkl   # Trained Linear Regression model
├── train_energy_data.csv   # Training dataset
├── test_energy_data.csv    # Testing dataset
└── README.md               # Project documentation
```

---

## ⚙️ Setup & Installation

### 1️⃣ Clone the repository

```bash
git clone <repository-url>
cd energy-consumption-predictor
```

### 2️⃣ Install dependencies

```bash
pip install streamlit pandas scikit-learn matplotlib seaborn joblib
```

---

## 🧩 Model Training

To train and save the Linear Regression model:

```bash
python energy.py
```

Outputs:  
✅ `best_energy_model.pkl` — serialized model used by the Streamlit app.

---

## 🖥️ Running the Streamlit App

Launch the web interface:

```bash
streamlit run app.py
```

Then open your browser to interact with the predictor, view predictions, and send reports via email.

---

## ✉️ Email Configuration

### Basic SMTP (Username/Password)

- Use your Gmail address and **App Password**.  

---

## 💡 Energy Optimization Logic

Suggestions are dynamically generated from user input and include:
- Efficient appliance utilization and smart zoning.
- HVAC optimization through insulation and sensor control.
- LED lighting and natural ventilation usage.
- Behavioral nudges for energy-saving habits.
- Off-peak operation scheduling for industrial use.

Each suggestion is context-aware, factoring in building type, occupancy, and climate.

---

## 🔍 Troubleshooting

| Issue | Resolution |
|-------|-------------|
| `best_energy_model.pkl` missing | Run `python energy.py` to retrain the model |
| Email not sending | Verify credentials |
| “Bad Credentials” | Check Google account security settings |
| Import errors | Reinstall dependencies or recreate the virtual environment |

---

## 🧑‍💻 Developer Notes

- All modules are modularized for easy integration with APIs or dashboards.  
- Future improvements:
  - Add **RandomForestRegressor / Polynomial Regression** for non-linear modeling.
  - Implement **Flask/Streamlit API endpoints** for headless deployment.
  - Integrate **Plotly dashboards** for interactive energy analytics.

---

## 📜 License

MIT License — Free for personal and commercial use with attribution.

---

## 🤝 Contributing

Contributions, issue reports, and feature requests are welcome.

To contribute:
```bash
git checkout -b feature/<feature-name>
git commit -m "Add <feature>"
git push origin feature/<feature-name>
```
Submit a Pull Request once ready.

---

## 🧾 Acknowledgments

Built with:
- **scikit-learn** – Machine Learning Model  
- **Streamlit** – UI Layer  
- **Google Gmail API** – Email Integration  

Inspired by sustainable AI-driven energy optimization research.

---
