# Customer_Success_222331.ipynb - Complete Model & Prediction Analysis

## Executive Summary

The notebook contains **4 core machine learning models** trained on 105,555 insurance policies that generate predictions. These predictions are exported to a CSV file for use in the database and Streamlit app.

**Status**: All models are trained in-notebook. **NONE are saved as .pkl files on disk** (except lifecycle_claim_model.pkl and underwriter_preprocess.pkl which are unrelated).

---

## 4 Essential Models

### Model 1: CHURN PREDICTION
**Purpose**: Predict probability each customer will lapse/cancel their policy

**Input Features** (12 total):
- Numeric (10): Premium, Seniority, Policies_in_force, Driver_age, Licence_years, Value_vehicle, Power, N_claims_history, R_Claims_history, Premium_to_Value
- Categorical (2): Distribution_channel, Area, Type_risk, Payment, Second_driver, Tenure_Segment

**Algorithm**: Random Forest Classifier
- n_estimators=200, max_depth=15, class_weight='balanced'

**Outputs**:
- `Churn_Probability`: 0-1 probability of lapse
- `Churn_Risk_Level`: Categorical (Critical/High/Moderate/Low)
- `Renewal_Risk_Score`: 0-1 renewal risk
- `Is_High_Renewal_Risk`: Boolean flag

**Performance**:
- ROC AUC: ~0.715
- PR AUC: Good calibration
- Recall: 71%+ (catches most churners)
- Precision: 40%+ (efficient targeting)

**Business Use**: Identify customers for retention outreach

---

### Model 2: CLAIMS FREQUENCY PREDICTION
**Purpose**: Predict probability a policy will have at least one claim

**Input Features** (14 total):
- Numeric (9): Premium, Seniority, Driver_age, Licence_years, Value_vehicle, Power, Cylinder_capacity, N_doors, Length, Weight, N_claims_history, R_Claims_history, Policies_in_force, Max_policies
- Categorical (5): Distribution_channel, Area, Type_risk, Payment, Second_driver, Type_fuel

**Algorithm**: Gradient Boosting Classifier
- n_estimators=150, max_depth=6, learning_rate=0.1

**Outputs**:
- `Claims_Probability`: 0-1 probability of claim
- `Expected_Claims_Cost`: Estimated cost in euros
- `Claims_Risk_Level`: Categorical
- `Pricing_Adequacy`: Premium adequacy ratio
- `Is_Underpriced`: Boolean flag

**Performance**:
- ROC AUC: ~0.923 (excellent discrimination)
- PR AUC: ~0.50+
- Recall: High (catches risky policies)

**Business Use**: Risk-based pricing, underwriting review, claims management

---

### Model 3: CLAIMS SEVERITY PREDICTION
**Purpose**: Predict actual claim cost if claim occurs

**Algorithm**: Gradient Boosting Regressor
**Output**: `Claims_Severity` - numerical cost estimate

---

### Model 4: CUSTOMER SEGMENT CLASSIFICATION (Journey Model)
**Purpose**: Segment customers for strategic prioritization

**Outputs**:
- `Customer_Segment`: One of {PROTECT, DEVELOP, MANAGE, EXIT}
  - **PROTECT**: High-value, high-risk (Platinum at churn risk) - intervene to keep
  - **DEVELOP**: High-value, low-risk (Platinum, loyal) - grow relationship
  - **MANAGE**: Medium value, medium risk (Standard) - maintain profitably
  - **EXIT**: Low value OR high churn (Bronze/churned) - minimize servicing costs

- `Customer_Lifetime_Value` (CLV): Predicted lifetime value in euros
  - Ranges ~€150-€500+ per customer
  - Distribution: Mean ~€244

- `CLV_Segment`: Categorical (Bronze/Silver/Gold/Platinum)
- `Channel_ROI`: Return on investment by distribution channel

---

## Where Model Predictions Are Generated

### Current Data Flow (In Notebook):

```
1. Load Motor vehicle insurance data.csv (105,555 rows)
   ↓
2. Data Cleaning & Feature Engineering
   - Create tenure segments, claim ratios, age calculations
   - Transform dates, encode categoricals
   ↓
3. Split Data (80/20 train/test, stratified)
   ↓
4. Train 4 Models in Parallel:
   - Model 1: Random Forest (Churn)
   - Model 2: Gradient Boosting (Claims Freq)
   - Model 3: Gradient Boosting (Severity)
   - Model 4: Segmentation + CLV
   ↓
5. Generate Predictions on FULL DATASET
   - All 105,555 policies get predictions
   ↓
6. Combine Predictions into df_enhanced
   - Merge with original data
   - Remove duplicates → ~53,502 unique customers
   ↓
7. Export to CSV: model_outputs/rag_model_predictions.csv
```

### Output File Location:
- **Expected**: `Automobile/model_outputs/rag_model_predictions.csv`
- **Actually contains**: 27 columns:
  - ID (customer identifier)
  - 26 prediction/output columns from the 4 models

---

## Critical Finding: NO .pkl FILES FOR THESE MODELS

| Model | Status | File |
|-------|--------|------|
| Churn (RF) | ✅ Trained in notebook | No .pkl saved |
| Claims Freq (GB) | ✅ Trained in notebook | No .pkl saved |
| Claims Severity (GB) | ✅ Trained in notebook | No .pkl saved |
| Segmentation | ✅ Logic in notebook | No .pkl saved |
| **lifecycle_claim_model.pkl** | Different model | In `/models/` |
| **underwriter_preprocess.pkl** | Preprocessing only | In `/models/` |

---

## Why the Notebook Approach is Better (For Now)

**Advantages**:
1. ✅ **Self-contained**: All logic visible in notebook
2. ✅ **Reproducible**: Run notebook → get predictions
3. ✅ **Debuggable**: Inspect outputs at each step
4. ✅ **Flexible**: Can retrain with new data

**Disadvantages**:
1. ❌ **Slow**: Retraining all models takes minutes
2. ❌ **Not production-ready**: Can't call from app directly
3. ❌ **Offline**: Requires manual execution
4. ❌ **Not versioned**: No model registry

---

## What You Need to Do

### Option A: Quick Fix (5 minutes)
1. Execute the Customer_Success_222331.ipynb notebook
2. Check that `model_outputs/rag_model_predictions.csv` is created
3. Use the `load_real_predictions.py` script I created to load into database
4. Restart Streamlit app

### Option B: Production-Ready (20 minutes)
1. Save the 4 models as .pkl files after training
2. Create a `generate_predictions.py` script that:
   - Loads the 4 .pkl models
   - Loads new insurance data
   - Generates predictions batch
   - Updates database
3. Schedule this to run weekly/monthly

### Option C: Real-Time API (1 hour)
1. Create a prediction API that:
   - Accepts policy details as JSON
   - Loads .pkl models at startup
   - Returns risk/value predictions
   - Streamlit app calls this API

---

## Immediate Action

The notebook is **ready to execute**. To get real predictions into your database:

```bash
# 1. Run notebook to generate CSV
jupyter nbconvert --to notebook --execute Customer_Success_222331.ipynb

# 2. Load into database
python load_real_predictions.py

# 3. Restart app
streamlit run app.py
```

**Expected result**: Database will have 53,502 real predictions (vs current 1,000 sample predictions)

---

## Questions This Answers

✅ **"Are the models saved?"** → No, they're in-notebook  
✅ **"Can we use .pkl files?"** → Could export them, but not currently done  
✅ **"How many predictions exist?"** → 105,555 (with 52K duplicates) = ~53K unique customers  
✅ **"What columns are generated?"** → 27 columns including churn prob, CLV, segment, etc.  
✅ **"Is the data real?"** → Yes, trained on 105,555 insurance policies  
✅ **"Why doesn't app show real data?"** → CSV not generated/loaded yet  

---

## Next Steps

1. **Execute notebook** to generate the predictions CSV
2. **Verify** `model_outputs/rag_model_predictions.csv` exists and has 53K+ rows
3. **Load** predictions into database using `load_real_predictions.py`
4. **Verify** app displays real portfolio metrics (€25M+ value, 53K customers, 28% avg churn)
5. **Consider** saving models as .pkl for faster retraining in future
