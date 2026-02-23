# 🚀 Customer Success Platform - Deployment Guide

## Overview

This Streamlit app provides a **Customer Success Platform** for insurance companies, integrating predictions from 8 models trained in `Auto_Analysis_Notebook.ipynb`.

### Features

✅ **Executive Dashboard** - Real-time KPIs and portfolio overview  
✅ **Customer Intelligence** - Detailed individual customer profiles  
✅ **Action Center** - Prioritized lists for proactive interventions  
✅ **Smart Search (RAG)** - Semantic customer search with filters  
✅ **Model Performance** - Analytics on 8 predictive models  

---

## Prerequisites

### 1. Models Must Be Trained

**Required:** Run the export cell in `Auto_Analysis_Notebook.ipynb` first!

This generates `model_outputs/rag_model_predictions.csv` with predictions from all 8 models:
- Model 1: Customer Retention (Churn)
- Model 2: Claims Frequency
- Model 3: Claim Severity
- Model 4: Customer Lifetime Value
- Model 5: Renewal Risk
- Model 6: Pricing Optimization
- Model 7: Customer Segmentation
- Model 8: Channel Attribution

### 2. Optional: RAG System

For the "Smart Search" feature, you need the enhanced FAISS index from `project_structure/rag.ipynb`:
- Run Steps 1-6 in rag.ipynb to create `project_structure/enhanced_faiss_index/`
- Without this, the Smart Search page will show a warning (other features work fine)

---

## Installation

### Option 1: Quick Start (5 minutes)

```bash
cd /Users/leonida/Documents/automobile_claims

# Install dependencies
pip install -r requirements_streamlit.txt

# Launch app
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`

### Option 2: Using Conda Environment

```bash
cd /Users/leonida/Documents/automobile_claims

# Create environment
conda create -n streamlit-app python=3.11
conda activate streamlit-app

# Install dependencies
pip install -r requirements_streamlit.txt

# Launch app
streamlit run app.py
```

### Option 3: Minimal Install (Without RAG)

If you don't need the Smart Search feature:

```bash
# Install only core dependencies
pip install streamlit pandas numpy plotly

# Launch app
streamlit run app.py
```

**Note:** Smart Search page will show a warning without RAG dependencies.

---

## File Structure

```
automobile_claims/
├── app.py                                    # Main Streamlit app
├── requirements_streamlit.txt                # Dependencies
├── DEPLOYMENT_GUIDE.md                       # This file
│
├── model_outputs/
│   └── rag_model_predictions.csv            # ✅ REQUIRED: Model predictions from Auto notebook
│
├── project_structure/
│   └── enhanced_faiss_index/                # Optional: For Smart Search
│       ├── index.faiss
│       └── index.pkl
│
├── Auto_Analysis_Notebook.ipynb             # Source: Models training
└── project_structure/rag.ipynb              # Source: RAG system
```

---

## Usage Guide

### Page 1: Executive Dashboard 📊

**Purpose:** High-level portfolio overview for executives and managers

**Key Metrics:**
- Total customers and at-risk count
- Total CLV and at-risk CLV
- Risk distribution across portfolio
- Customer segment breakdown
- Action priority matrix (Risk vs Value)

**Use Case:** Weekly executive reviews, portfolio health monitoring

---

### Page 2: Customer Intelligence 👥

**Purpose:** Deep dive into individual customer profiles

**Features:**
- Customer search by ID or random selection
- Complete risk assessment (churn, claims, renewal)
- Value metrics (CLV, pricing adequacy, expected costs)
- Policy details and history
- Recommended actions
- Comparison to portfolio benchmarks

**Use Case:** Agent preparation before customer calls, retention planning

---

### Page 3: Action Center 🎯

**Purpose:** Prioritized lists for customer success teams

**Four Action Lists:**

1. **🚨 Critical Risk** - Immediate churn intervention needed
2. **💎 PROTECT Segment** - High value retention priority
3. **📈 DEVELOP Segment** - Growth and upsell opportunities
4. **⚠️ Claims Risk** - Monitoring and pricing adjustments

**Features:**
- Sortable tables with key metrics
- Export to CSV for CRM integration
- CLV-based prioritization

**Use Case:** Daily action lists for customer success teams

---

### Page 4: Smart Search (RAG) 🔍

**Purpose:** Natural language search across customer base

**Features:**
- Semantic search powered by FAISS
- Advanced filters (segment, risk, CLV)
- Metadata-aware retrieval
- Example queries

**Requirements:** Enhanced FAISS index from rag.ipynb

**Use Case:** Ad-hoc queries like "high value customers at risk in urban areas"

---

### Page 5: Model Performance 📈

**Purpose:** Model analytics and data quality monitoring

**Insights:**
- 8 model summary with performance metrics
- Prediction distributions
- CLV analysis by segment
- Feature importance rankings
- Data quality metrics

**Use Case:** Model monitoring, business intelligence

---

## Customization

### Branding

Edit CSS in `app.py` (lines 31-86) to match your company colors:

```python
.metric-card {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    # Change to your brand colors
}
```

### Filters

Modify sidebar filters in `main()` function (lines 142-162):
- Add new segments
- Adjust risk thresholds
- Include additional metadata filters

### Action Lists

Customize action prioritization in `show_action_center()` (lines 500-650):
- Change sorting logic
- Add custom business rules
- Modify display columns

---

## Performance

### Dataset Size

- **Tested:** 105,555 customers
- **Load Time:** ~2-3 seconds
- **Memory:** ~500MB RAM

### Optimization Tips

1. **Cache data loading:**
   ```python
   @st.cache_data  # Already implemented
   def load_data():
       ...
   ```

2. **Limit table rows:**
   - Default: 50 rows per action list
   - Adjust in display code if needed

3. **RAG search:**
   - FAISS TF-IDF: ~100ms per query
   - Adjust `k_results` for speed vs coverage

---

## Troubleshooting

### Error: "Data file not found"

**Cause:** `rag_model_predictions.csv` not generated

**Solution:**
```bash
# Open Auto_Analysis_Notebook.ipynb
# Run the export cell (near the end, titled "RAG Integration: Export Model Predictions")
# This creates model_outputs/rag_model_predictions.csv
```

### Error: "Missing required columns"

**Cause:** Old version of predictions CSV

**Solution:**
```bash
# Re-run the export cell in Auto_Analysis_Notebook.ipynb
# Ensure you have the latest version with all 27 columns
```

### Warning: "RAG system not available"

**Cause:** Enhanced FAISS index not created

**Solution:**
```bash
# Option 1: Create the index
# Open project_structure/rag.ipynb
# Run Steps 1-6 to create enhanced_faiss_index/

# Option 2: Use app without Smart Search
# All other features work fine without RAG
```

### Error: "Module not found: langchain"

**Cause:** RAG dependencies not installed

**Solution:**
```bash
# Full install
pip install -r requirements_streamlit.txt

# Or skip RAG features
pip install streamlit pandas numpy plotly
```

---

## Deployment Options

### Local Development

```bash
streamlit run app.py
# Access at http://localhost:8501
```

### Network Access (LAN)

```bash
streamlit run app.py --server.address 0.0.0.0
# Access from other devices at http://<your-ip>:8501
```

### Streamlit Cloud (Free Hosting)

1. Push code to GitHub
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Connect repository
4. Deploy with one click

**Note:** Upload `model_outputs/rag_model_predictions.csv` to GitHub

### Docker (Production)

```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements_streamlit.txt .
RUN pip install -r requirements_streamlit.txt

COPY app.py .
COPY model_outputs/ model_outputs/
COPY project_structure/enhanced_faiss_index/ project_structure/enhanced_faiss_index/

EXPOSE 8501

CMD ["streamlit", "run", "app.py", "--server.address", "0.0.0.0"]
```

```bash
docker build -t insurance-platform .
docker run -p 8501:8501 insurance-platform
```

---

## Data Security

### Recommendations

1. **Authentication:** Add Streamlit authentication for production
   ```python
   # Add to app.py
   import streamlit_authenticator as stauth
   ```

2. **Data Encryption:** Encrypt `rag_model_predictions.csv` at rest

3. **Access Control:** Implement role-based access (agent vs manager)

4. **Audit Logging:** Track customer lookups and data exports

5. **PII Protection:** Mask sensitive fields in exports

---

## Support

### Documentation

- **Auto_Analysis_Notebook.ipynb** - Model training and export
- **project_structure/rag.ipynb** - RAG system creation
- **app.py** - Full source code with comments

### Common Issues

| Issue | Solution |
|-------|----------|
| Missing data file | Run export cell in Auto notebook |
| RAG not working | Run Steps 1-6 in rag.ipynb |
| Slow performance | Reduce dataset size or add pagination |
| Styling issues | Clear browser cache, check CSS in app.py |

---

## Next Steps

### Enhancements

1. **Real-time Updates:** Connect to live database
2. **CRM Integration:** Export actions to Salesforce/HubSpot
3. **Email Alerts:** Notify agents of critical risk customers
4. **Mobile App:** Responsive design for tablets
5. **A/B Testing:** Track intervention effectiveness

### Model Improvements

1. **Run Optimization:** Use Options 1 or 2 in Auto notebook
2. **Retrain Schedule:** Weekly/monthly with new data
3. **Drift Monitoring:** Track prediction stability
4. **Feedback Loop:** Incorporate agent actions into training

---

## Version History

- **v1.0** (Dec 2025) - Initial release
  - 5 pages (Dashboard, Intelligence, Actions, Search, Performance)
  - 8 models integrated
  - RAG system support
  - Export functionality

---

## License

Internal use only - Insurance company proprietary system

---

**Ready to launch?** Run `streamlit run app.py` and start improving customer success! 🚀
