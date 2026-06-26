# 📈 CSV / Excel Anomaly & Trend Detector

A lightweight Python + Streamlit app that lets you upload any CSV or Excel file and automatically detect anomalies and trends in your data — no coding required after setup.

---

## 🧠 What It Does

- Upload any **CSV or Excel** file
- Pick a date/X-axis column and a numeric column to analyze
- Choose a detection method
- Instantly see a **trend chart** with anomalies highlighted in red
- View a **summary table** of all flagged data points

---

## 🗂️ Project Structure

```
anomaly_detector/
├── app.py              # Streamlit UI — the main entry point
├── detector.py         # Anomaly detection logic (Z-Score, IQR, Isolation Forest)
├── visualizer.py       # Plotly chart generation
├── requirements.txt    # All Python dependencies
└── sales_data.csv      # Sample dataset to test the app
```

---

## ⚙️ Setup & Installation

### 1. Clone or create the project folder

```bash
mkdir anomaly_detector
cd anomaly_detector
```

### 2. (Optional but recommended) Create a virtual environment

```bash
python -m venv venv

# Activate it:
# On Mac/Linux:
source venv/bin/activate

# On Windows:
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the app

```bash
streamlit run app.py
```

Your browser will open automatically at `http://localhost:8501`

---

## 📦 Dependencies

| Package | Purpose |
|--------|---------|
| `streamlit` | Web UI — file upload, controls, layout |
| `pandas` | Load and manipulate CSV/Excel data |
| `numpy` | Numerical operations |
| `scipy` | Z-Score calculation |
| `scikit-learn` | Isolation Forest ML model |
| `plotly` | Interactive trend charts |
| `openpyxl` | Read `.xlsx` Excel files |

Install all at once:
```bash
pip install streamlit pandas numpy scipy scikit-learn plotly openpyxl
```

---

## 🚀 How to Use the App

1. **Upload your file** — CSV or Excel (.xlsx) accepted
2. **Preview your data** — first few rows shown automatically
3. **Select X-axis column** — usually a date or sequential ID column
4. **Select Value column** — the numeric column you want to analyze
5. **Choose a detection method** — see explanation below
6. **Click "Run Detection"** — chart and anomaly table appear instantly

---

## 🔍 Detection Methods Explained

### Z-Score
Best for: **Sudden large spikes or drops**

Measures how many standard deviations a data point is from the mean. Any point beyond 3 standard deviations is flagged.

```
Z = (value - mean) / standard_deviation
Flag if |Z| > 3
```

✅ Great for: Sales spikes, traffic surges  
⚠️ Sensitive to: Datasets with very high variance

---

### IQR (Interquartile Range)
Best for: **Consistent data with occasional outliers**

Looks at the middle 50% of your data and flags anything that falls too far outside that range.

```
IQR = Q3 - Q1
Flag if value < Q1 - 1.5×IQR  OR  value > Q3 + 1.5×IQR
```

✅ Great for: Returns, inventory counts, error rates  
⚠️ Sensitive to: Data that is naturally skewed

---

### Isolation Forest
Best for: **Complex or subtle anomalies**

A machine learning method that isolates unusual points by randomly partitioning the data. Points that are easier to isolate are more likely to be anomalies.

```
contamination = 0.05  →  expects ~5% of data to be anomalies
```

✅ Great for: Multi-pattern data, when you're unsure what to look for  
⚠️ Sensitive to: Very small datasets (needs enough rows to learn from)

---

## 🧪 Testing with Sample Data

A sample file `sales_data.csv` is included with **intentional anomalies hidden inside**.

| Date | Column | Anomaly |
|------|--------|---------|
| Jan 15 | `sales` | Spike to 62,000 (normal ~15,000) |
| Feb 13 | `sales` | Drop to 2,100 (possible outage) |
| Feb 14 | `website_traffic` | Traffic jumps to 9,800 (Valentine's Day) |
| Mar 30 | `returns` | Returns shoot to 142 (normal ~11) |

**Suggested test steps:**
1. Upload `sales_data.csv`
2. Set `date` as the X-axis
3. Set `sales` as the Value column
4. Try all three detection methods and compare results
5. Switch to `returns` column — see how IQR catches that outlier best

---

## 🔧 Extending the App

Here are some ideas to build on top of this project:

### Add a download button
```python
st.download_button(
    label="Download Anomalies as CSV",
    data=anomalies.to_csv(index=False),
    file_name="anomalies.csv",
    mime="text/csv"
)
```

### Auto-detect date columns
```python
for col in df.columns:
    try:
        df[col] = pd.to_datetime(df[col])
    except:
        pass
```

### Add anomaly severity scoring
```python
from scipy import stats

def severity_score(series):
    return np.abs(stats.zscore(series)).round(2)

df["severity"] = severity_score(df[y_col])
```

### Analyze multiple columns at once
```python
selected_cols = st.multiselect("Select columns to analyze", numeric_cols)
for col in selected_cols:
    result = run_detection(df.copy(), col, method)
```

---

## 📁 Supported File Formats

| Format | Extension | Notes |
|--------|-----------|-------|
| CSV | `.csv` | Any delimiter, auto-detected |
| Excel | `.xlsx` | First sheet is loaded by default |

---

## 🐛 Common Issues

**App doesn't open in browser?**  
Manually go to `http://localhost:8501`

**Excel file not loading?**  
Make sure `openpyxl` is installed: `pip install openpyxl`

**No anomalies detected?**  
Try switching the detection method. Z-Score may miss subtle anomalies — try IQR or Isolation Forest.

**Too many anomalies flagged?**  
For Z-Score, increase the threshold from `3.0` to `3.5` in `detector.py`.  
For Isolation Forest, lower the `contamination` value from `0.05` to `0.02`.

---

## 📄 License

MIT License — free to use, modify, and distribute.