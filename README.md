# 🚗 Karbima Care - Intelligent Insurance Brokerage Platform

## **Kenya's Most Connected Auto Insurance Broker** - AI-Powered Risk Management

[![Status](https://img.shields.io/badge/Status-Production_Ready-brightgreen)](#)
[![ML Models](https://img.shields.io/badge/ML_Models-4_Production-blue)](#-machine-learning-models)
[![RAG Documents](https://img.shields.io/badge/RAG_Indexed-105%2C555_docs-green)](#-rag-retrieval-augmented-generation-system)
[![Dataset](https://img.shields.io/badge/Dataset-105%2C555_policies-orange)](#-dataset-statistics)
[![Visualizations](https://img.shields.io/badge/Visualizations-14_Charts-purple)](#-exploratory-data-analysis)
[![OCR](https://img.shields.io/badge/OCR-Tesseract_Enabled-yellow)](#-ocr-document-processing)

A comprehensive, production-grade ML/AI platform for motor vehicle insurance brokerage in Kenya. Features **4 production ML models**, a **RAG-based knowledge system** with 105,555 indexed documents via FAISS (4-hour indexing), **OCR document processing** with Tesseract, and **LLM integration** via Ollama for intelligent customer assistance.

---

## 📊 **Project Overview**

Karbima Care is building Kenya's most advanced insurance brokerage platform, combining:
- **Machine Learning** for churn prediction, claims probability, and survival analysis
- **RAG (Retrieval-Augmented Generation)** with FAISS vector database for intelligent document retrieval
- **OCR Processing** for automated document verification (logbooks, licenses, IDs)
- **LLM Integration** via Ollama (phi3:mini) for natural language interactions
- **Multi-portal Architecture** for customers, agents, and administrators
- **Rate Comparison** across multiple Kenyan insurers (Jubilee, Britam, APA, CIC, UAP, Madison)

---

## 📓 **Methodology Notebook**

### `Insurance_Agent_Platform_Methodology.ipynb`

A comprehensive **75-cell production notebook** documenting the complete data science lifecycle:

| Section | Cells | Description |
|---------|-------|-------------|
| **1. Introduction** | 1 | Platform overview and objectives |
| **2. Problem Statement** | 1 | Insurance industry challenges in Kenya |
| **3. Specific Challenges** | 1 | Agent-centric platform requirements |
| **4. Project Objectives** | 1 | Measurable goals and KPIs |
| **5. Data Understanding** | 9 | Data loading, profiling, claims analysis |
| **6. Data Preparation** | 5 | Cleaning, transformations, feature engineering |
| **7. Exploratory Data Analysis** | 22 | 14 visualizations with insights |
| **8. Model Documentation** | 16 | 4 ML models + NLP/RAG + OCR + LLM |
| **9. Model Evaluation** | 2 | Performance metrics and business impact |
| **10. Strategic Recommendations** | 4 | Actionable business insights |
| **11. Implementation Roadmap** | 6 | 12-week phased deployment plan |
| **12. Conclusion** | 7 | Executive summary and next steps |

### Key Features:
- ✅ **14 production-quality visualizations** saved to `/visualizations/`
- ✅ **Claims type analysis** from 7,366 claim records
- ✅ **FAISS RAG documentation** with 4-hour indexing details
- ✅ **OCR pipeline architecture** with Tesseract + OpenCV
- ✅ **LLM integration patterns** with Ollama phi3:mini
- ✅ **Business impact quantification** with ROI projections

---

## 🧠 **Machine Learning Models**

### Production Models (Saved & Ready)

| Model | Type | Metric | Score | File Size |
|-------|------|--------|-------|-----------|
| **Churn Prediction v2.0** | VotingClassifier (RF+GB+LR) | ROC-AUC | **0.8291** | 80 MB |
| **Lifecycle Claims** | GradientBoostingClassifier | ROC-AUC | **0.8792** | 1.7 MB |
| **Survival Analysis** | Cox Proportional Hazards | C-Index | **0.5982** | 9.5 MB |
| **Integrated System** | Combined Pipeline | Multi-metric | **Various** | 91 MB |

### Model 1: Churn Prediction (Customer Retention)

#### Model Output Analysis
![Churn Model Evaluation](model_outputs/churn_model_evaluation.png)
![Churn Feature Importance](model_outputs/churn_feature_importance.png)

```
📊 Performance Metrics:
   - ROC-AUC:   0.8291
   - Recall:    66.2% (catches 2/3 of churners)
   - Precision: 50.1%
   - F1-Score:  0.5701

🔧 Technical Details:
   - Algorithm: VotingClassifier (RandomForest + GradientBoosting + LogisticRegression)
   - Preprocessing: SMOTE oversampling for class imbalance
   - Features: 25 engineered features
   - Threshold: Optimized for recall (0.35)

💼 Business Value:
   - Identify customers at risk of lapsing
   - Enable proactive retention campaigns
   - 66% of potential churners flagged for intervention
   - Potential savings: KES 2.1M annually
```

### Model 2: Lifecycle Claim Probability

#### Model Output Analysis
![Claims Model Evaluation](model_outputs/claims_model_evaluation.png)
![Claims Feature Importance](model_outputs/claims_feature_importance.png)

```
📊 Performance Metrics:
   - ROC-AUC:   0.8792
   - Accuracy:  83.95%
   - Recall:    55.99%
   - F1-Score:  0.5523

🔧 Technical Details:
   - Algorithm: GradientBoostingClassifier
   - Features: 23 lifecycle-aware features
   - Policy Stages: New (0-1yr), Growing (1-3yr), Mature (3-7yr), Long-term (7+yr)

💼 Business Value:
   - Predict claim likelihood by policy lifecycle stage
   - Reserve planning based on policy age
   - Risk-based pricing recommendations
```

### Model 3: Cox Survival Analysis (Time-to-Claim)
```
📊 Performance Metrics:
   - C-Index (Train): 0.6000
   - C-Index (Test):  0.5982

🔧 Technical Details:
   - Algorithm: CoxPHFitter (lifelines library)
   - Features: 8 survival-relevant features
   - Output: Hazard ratios and survival curves

💼 Business Value:
   - Predict WHEN claims will occur, not just IF
   - Reserve timing and capacity planning
   - Reinsurance treaty negotiations
```

### Model 4: Integrated ML System
```
📊 Combined Pipeline:
   - All 3 models in unified artifact
   - Shared preprocessing pipeline
   - Consistent feature engineering
   - Production deployment ready

💼 Business Value:
   - Single API endpoint for all predictions
   - Reduced operational complexity
   - Consistent risk scoring across models
```

---

## 📈 **Strategy & Optimization Insights**

Leveraging our ML models, we've derived actionable business strategies:

#### 1. Customer Lifetime Value (CLV) & Pricing Optimization
![CLV Analysis](model_outputs/clv_analysis.png)
![Pricing Optimization](model_outputs/pricing_optimization.png)
*Insights: Identifying high-value customer segments and optimizing premium rates to balance retention with profitability.*

#### 2. Renewal Risk & Segment Migration
![Renewal Risk Analysis](model_outputs/renewal_risk_analysis.png)
![Segment Migration](model_outputs/segment_migration.png)
*Insights: Tracking how customers move between risk segments over time and proactively managing renewal risks.*

---

## 🔍 **RAG (Retrieval-Augmented Generation) System**

### FAISS Vector Database

```
✅ FAISS Index Built: 155 MB
✅ Documents Indexed: 105,555 policy records
✅ Document Store: 128 MB (pickled)
✅ Total Size: ~289 MB
✅ Indexing Time: ~4 hours (full corpus)
✅ Query Latency: <50ms
```

### RAG Architecture
```python
# Embedding Model
from sentence_transformers import SentenceTransformer
model = SentenceTransformer('all-MiniLM-L6-v2')  # 384-dim embeddings

# Vector Store
vector_db/
├── faiss.index      # 155 MB - FAISS similarity search index
├── documents.pkl    # 128 MB - Original documents for retrieval
└── metadata.json    # Index configuration
```

### FAISS vs ChromaDB Decision

| Aspect | FAISS (Selected) | ChromaDB (Alternative) |
|--------|------------------|------------------------|
| **Indexing Time** | ~4 hours for 105K docs | Slower at scale |
| **Memory Usage** | Efficient binary index | Higher memory overhead |
| **Stability** | Excellent at scale | Some issues with large datasets |
| **Query Speed** | <50ms | Comparable |
| **Persistence** | Binary files | SQLite-based |

> **Note**: We initially tested ChromaDB but encountered memory and stability challenges with 100K+ documents. FAISS proved more reliable for our production use case.

### Document Structure
Each policy record is converted to a searchable document containing:
- Policy lifecycle information (start date, renewals, lapse status)
- Customer demographics (age, driving experience)
- Vehicle specifications (power, cylinder capacity, value, fuel type)
- Claims history (count, cost, frequency)
- Risk classification and premium information

### RAG Capabilities
- **Semantic Search**: Find similar policies based on natural language queries
- **Context Retrieval**: Pull relevant policy information for LLM augmentation
- **Knowledge Base**: 105,555 real insurance policy examples
- **Production Ready**: Tested with Ollama LLM integration

---

## 📷 **OCR Document Processing**

### Tesseract + OpenCV Pipeline

```python
# OCR Engine Configuration
import pytesseract
import cv2

# Supported Document Types
document_types = {
    'logbook': 'Vehicle registration documents',
    'license': 'Driving licenses (DL categories)',
    'national_id': 'National ID cards',
    'insurance_card': 'Previous insurance certificates',
    'claim_form': 'Physical claim submission forms'
}
```

### OCR Pipeline Architecture
```
Document Upload → Image Preprocessing → Text Extraction → Field Parsing → Validation
       │                  │                   │               │              │
       ▼                  ▼                   ▼               ▼              ▼
   [Image]    →  [OpenCV denoise]  → [Tesseract OCR] → [Regex/NLP] → [Database]
                 [deskew, enhance]    [PSM modes]      [Named Entity]  [Verified]
```

### Preprocessing Steps
1. **Grayscale Conversion**: Remove color noise
2. **Adaptive Thresholding**: Handle varying lighting
3. **Deskewing**: Correct document rotation
4. **Noise Reduction**: Remove artifacts
5. **Contrast Enhancement**: Improve text visibility

### Extracted Fields by Document Type

| Document | Extracted Fields |
|----------|-----------------|
| **Logbook** | Registration number, chassis number, owner name, engine capacity |
| **License** | License number, categories, expiry date, holder name |
| **National ID** | ID number, full name, date of birth |
| **Insurance Card** | Policy number, insurer, cover type, validity period |

---

## 🤖 **LLM Integration (Ollama)**

### Local LLM Configuration

```python
# Ollama Integration
from langchain_community.llms import Ollama

llm = Ollama(
    model="phi3:mini",  # Lightweight, fast responses
    base_url="http://localhost:11434"
)
```

### LLM Use Cases

| Use Case | Description | Model |
|----------|-------------|-------|
| **Quote Assistance** | Natural language quote requests | phi3:mini |
| **Policy Explanations** | Explain coverage terms in simple language | phi3:mini |
| **Claims Guidance** | Step-by-step claims filing assistance | phi3:mini |
| **RAG Queries** | Answer questions using policy knowledge base | phi3:mini + FAISS |

### RAG + LLM Pipeline
```
User Query → Embedding → FAISS Search → Top-K Documents → LLM Context → Response
     │           │            │              │                │            │
     ▼           ▼            ▼              ▼                ▼            ▼
 "Compare    [384-dim]    [Similarity]   [5 relevant      [Augmented   [Natural
  policies     vector       search]       policies]        prompt]     language]
  for SUVs"
```

---

## 📊 **Exploratory Data Analysis**

### Key Visualizations

All visualizations are saved in the [visualizations/](visualizations/) folder. Here are some of the key insights from our analysis:

#### 1. Portfolio Churn & Claims Distribution
![Portfolio Churn Distribution](automobile_claims/visualizations/01_portfolio_churn_distribution.png)
![Claims Distribution](automobile_claims/visualizations/02_claims_distribution.png)
*Insights: 19.2% churn rate and 18.6% claims rate across the portfolio.*

#### 2. Demographics & Risk Analysis
![Churn by Age Group](automobile_claims/visualizations/04_churn_by_age_group.png)
![Age Distribution](automobile_claims/visualizations/03_age_distribution.png)
*Insights: Highest churn rates observed in the 18-25 age segment.*

#### 3. Financial & Correlation Analysis
![Premium Analysis](automobile_claims/visualizations/07_premium_analysis.png)
![Correlation Heatmap](automobile_claims/visualizations/10_correlation_heatmap.png)
*Description: Understanding the drivers of premium costs and feature dependencies.*

#### 4. Claims & Operational Distribution
![Claims Severity Analysis](automobile_claims/visualizations/11_claims_severity_analysis.png)
![Distribution Channel](automobile_claims/visualizations/05b_distribution_channel.png)
*Description: Distribution of claims severity and performance across different distribution channels.*

---

## 📈 **Dataset Statistics**

### Primary Dataset: `Motor_vehicle_insurance_data.csv`
| Metric | Value |
|--------|-------|
| Total Policies | 105,555 |
| Columns | 30 features |
| Period | November 2013 - November 2019 |
| File Size | 14 MB |
| Churn/Lapse Rate | 19.2% (20,008 policies) |
| Claims Rate | 18.6% of policies |
| Average Premium | €315.89 |

### Claims Dataset: `sample_type_claim.csv`
| Metric | Value |
|--------|-------|
| Total Claim Records | 7,366 |
| Unique Policies | 5,255 |
| Total Claims Cost | $4,300,951.67 |
| Average Cost/Claim | $583.89 |
| Claim Types | 9 categories |

### Claims Type Distribution

| Claim Type | Count | % | Avg Cost | Total Cost |
|------------|-------|---|----------|------------|
| **Travel Assistance** | 4,156 | 56.4% | $105 | $437,851 |
| **Complaint** | 1,266 | 17.2% | $687 | $869,457 |
| **Broken Windows** | 735 | 10.0% | $279 | $204,702 |
| **Negligence** | 722 | 9.8% | $2,733 | **$1,973,411** |
| All Risks | 362 | 4.9% | $1,456 | $526,941 |
| Theft | 46 | 0.6% | $629 | $28,917 |
| Injuries | 41 | 0.6% | $4,413 | $180,951 |
| Other | 35 | 0.5% | $1,893 | $66,241 |
| Fire | 3 | 0.04% | $4,160 | $12,480 |

> **Key Insight**: Negligence claims represent only 9.8% of claims but account for **45.9% of total claims cost** ($1.97M).

### Risk Distribution
| Risk Level | Count | Percentage |
|------------|-------|------------|
| Low (1) | 8,502 | 8.1% |
| Medium (2) | 13,212 | 12.5% |
| High (3) | 82,990 | 78.6% |
| Very High (4) | 851 | 0.8% |

---

## 🛠️ **Technology Stack**

### Complete Architecture

```
┌─────────────────────────────────────────────────────────────────────────┐
│                        KARBIMA CARE PLATFORM                            │
├─────────────────────────────────────────────────────────────────────────┤
│  FRONTEND          │  BACKEND           │  AI/ML LAYER                  │
│  ─────────         │  ───────           │  ───────────                  │
│  • Customer Portal │  • FastAPI         │  • Churn Model (AUC 0.83)     │
│  • Agent Portal    │  • REST Endpoints  │  • Claims Model (AUC 0.88)    │
│  • Admin Portal    │  • Auth/JWT        │  • Survival Model (C-Idx 0.60)│
├─────────────────────────────────────────────────────────────────────────┤
│  DATA LAYER        │  NLP/RAG           │  DOCUMENT PROCESSING          │
│  ──────────        │  ───────           │  ───────────────────          │
│  • 105K Policies   │  • FAISS Index     │  • Tesseract OCR              │
│  • 7.3K Claims     │  • MiniLM-L6-v2    │  • OpenCV Preprocessing       │
│  • MySQL/SQLite    │  • Ollama phi3     │  • Document Validation        │
└─────────────────────────────────────────────────────────────────────────┘
```

### Backend Technologies
| Technology | Purpose | Version |
|------------|---------|---------|
| **Python** | Core language | 3.9+ |
| **FastAPI** | REST API framework | Latest |
| **scikit-learn** | ML models (RF, GB, LR) | Latest |
| **lifelines** | Survival analysis (Cox PH) | Latest |
| **FAISS** | Vector similarity search | Latest |
| **sentence-transformers** | Text embeddings | all-MiniLM-L6-v2 |
| **Tesseract** | OCR engine | 5.0+ |
| **OpenCV** | Image preprocessing | Latest |
| **Ollama** | Local LLM inference | phi3:mini |

### Data Storage
| Technology | Purpose | Size |
|------------|---------|------|
| **CSV** | Raw data storage | ~15 MB |
| **Pickle** | Model serialization | ~180 MB |
| **FAISS Index** | Vector database | 289 MB |

---

## 🌐 **Frontend Vision**

### Three-Portal Architecture

#### 1. **Customer Portal** 👥
- AI-powered chatbot for instant quote requests
- Compare insurance rates from 6+ Kenyan insurers
- View rate percentages (not calculated premiums)
- Simple claims filing process
- Policy renewal tracking

#### 2. **Agent Portal** 👔
- Shareable AI chatbot link (WhatsApp, Facebook, SMS, Email)
- Rate calculator showing percentage ranges by insurer
- Customer inquiry management from bot conversations
- Commission tracking and payout visibility
- ML-powered risk assessment for each quote

#### 3. **Admin Portal** ⚙️
- Comprehensive dashboard with real ML metrics
- Underwriting queue with rate-based approvals
- ML model performance monitoring
- Claims type distribution analytics
- Fraud detection alerts

### Rate-Based Quoting System
| Cover Type | Rate Range |
|------------|------------|
| Third Party Only (TPO) | 3.0% - 4.0% |
| Third Party Fire & Theft (TPFT) | 4.0% - 5.0% |
| Comprehensive | 5.0% - 7.5% |

**Formula**: `Premium = Rate × Vehicle Value`

---

## 📁 **Project Structure**

```
automobile_claims/
├── Insurance_Agent_Platform_Methodology.ipynb  # 75-cell production notebook
├── Motor_vehicle_insurance_data.csv            # Main dataset (105,555 records)
├── sample_type_claim.csv                       # Claims type data (7,366 records)
├── Descriptive_of_the_variables.xlsx           # Variable dictionary
├── README.md                                   # This file
├── .gitignore                                  # Git exclusions
│
├── models/                                     # Trained ML models (~180 MB)
│   ├── churn_model_*.pkl
│   ├── lifecycle_claim_model_*.pkl
│   ├── survival_model_*.pkl
│   └── insurance_ml_system_*.pkl
│
├── vector_db/                                  # RAG vector database (~289 MB)
│   ├── faiss.index
│   ├── documents.pkl
│   └── metadata.json
│
├── visualizations/                             # 14 EDA charts
│   ├── 01_portfolio_churn_distribution.png
│   ├── 02_claims_distribution.png
│   ├── ... (12 more)
│   └── 13_claims_cost_by_type.png
│
├── project_structure/
│   ├── api/                                    # FastAPI backend
│   │   ├── brokerage_api.py
│   │   ├── retrieval.py                        # RAG retrieval
│   │   ├── index_data.py                       # FAISS indexing
│   │   ├── llm.py                              # Ollama integration
│   │   └── ocr_engine.py                       # OCR processing
│   │
│   └── frontend/brokerage/                     # Karbima Care portals
│       ├── index.html                          # Customer portal
│       ├── agent-portal.html                   # Agent portal
│       └── admin-portal.html                   # Admin portal
│
└── auto.ipynb                                  # Initial EDA notebook
```

---

## 🚀 **Getting Started**

### Prerequisites
```bash
Python 3.9+
Tesseract OCR 5.0+
Ollama (optional, for LLM features)
```

### Installation
```bash
# Clone repository
git clone https://github.com/VAL-Jerono/Automobile.git
cd Automobile

# Create virtual environment
python -m venv venv
source venv/bin/activate  # macOS/Linux
# venv\Scripts\activate   # Windows

# Install dependencies
pip install -r requirements.txt

# Install Tesseract (macOS)
brew install tesseract

# Install Ollama (optional)
curl https://ollama.ai/install.sh | sh
ollama pull phi3:mini
```

### Run the Platform
```bash
# Start API server
cd project_structure/api
uvicorn brokerage_api:app --reload --port 8000

# Start frontend (separate terminal)
cd project_structure/frontend/brokerage
python3 -m http.server 3001

# Access portals
# Customer: http://localhost:3001
# Agent:    http://localhost:3001/agent-portal.html
# Admin:    http://localhost:3001/admin-portal.html
```

### Load ML Models
```python
import joblib

# Load churn model
churn_artifact = joblib.load('models/churn_model_20251209_094706.pkl')
model = churn_artifact['model']
scaler = churn_artifact['scaler']
features = churn_artifact['features']

# Make predictions
X_new_scaled = scaler.transform(X_new[features])
churn_prob = model.predict_proba(X_new_scaled)[:, 1]
```

---

## 🎯 **Roadmap**

### ✅ Phase 1: Foundation (Completed)
- [x] Comprehensive EDA on 105,555 policies
- [x] Churn prediction model (AUC 0.83)
- [x] Lifecycle claims model (AUC 0.88)
- [x] Cox survival analysis (C-Index 0.60)
- [x] RAG vector database with FAISS (105K documents)
- [x] OCR pipeline architecture
- [x] LLM integration patterns
- [x] 14 production visualizations
- [x] Methodology notebook (75 cells)

### ⏳ Phase 2: Integration (In Progress)
- [ ] LLM query endpoints
- [ ] OCR document upload API
- [ ] Real-time model predictions
- [ ] Frontend interactivity

### 📋 Phase 3: Deployment (Planned)
- [ ] WhatsApp/Facebook bot integration
- [ ] Insurer API connections
- [ ] Production deployment (AWS/GCP)
- [ ] Mobile-responsive design

---

## 💼 **Business Impact**

### Quantified Value

| Metric | Current | With Platform | Improvement |
|--------|---------|---------------|-------------|
| **Churn Detection** | 20% | 66% | +230% |
| **Quote Time** | 30 min | 5 min | -83% |
| **Document Processing** | Manual | Automated | 90% faster |
| **Risk Assessment** | Subjective | ML-based | Data-driven |

### Annual ROI Projection
```
Customer Retention Savings:     KES 2,100,000
Operational Efficiency Gains:   KES 1,500,000
Fraud Prevention:               KES   800,000
────────────────────────────────────────────
Total Annual Value:             KES 4,400,000
```

---

## 👥 **Team**

- **Repository**: [VAL-Jerono/Automobile](https://github.com/VAL-Jerono/Automobile)
- **Platform**: Karbima Care Insurance Brokers
- **Location**: Nairobi, Kenya

---

## 📄 **License**

Research & Development Project

---

**Version**: 3.0.0 (ML + RAG + OCR + LLM Complete)  
**Last Updated**: December 10, 2025  
**Status**: ✅ Backend Complete, Frontend In Progress  
**Next Milestone**: API Deployment & Agent Bot Functionality




