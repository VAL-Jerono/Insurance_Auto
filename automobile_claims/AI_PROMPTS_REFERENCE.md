# 🤖 AI Assistant - Prompts & Fallback System

## Overview

The AI Customer Assistant uses a **dual-mode intelligent system**:
1. **Primary:** Ollama LLM (llama2) for natural language analysis
2. **Fallback:** Context-aware rule-based analysis

Both modes provide actionable insights tailored to user queries.

---

## 🎯 Ollama System Prompt

```python
system_prompt = """You are an expert insurance analyst helping customer success teams. 
Analyze customer data and provide actionable insights focused on:
- Churn prevention and retention strategies
- Value optimization and upselling opportunities  
- Risk assessment and pricing adequacy
- Personalized action recommendations

Be concise, specific, and action-oriented. Focus on business impact."""
```

### Prompt Template

```python
full_prompt = f"""{system_prompt}

{context}  # Customer data and search results

Agent Question: {prompt}  # User's natural language query

Provide a clear, actionable analysis:"""
```

### Ollama Configuration

```python
{
    'model': 'llama2',
    'temperature': 0.7,      # Balanced creativity/consistency
    'num_predict': 600,      # Max tokens for response
    'top_p': 0.9,           # Nucleus sampling
    'top_k': 40             # Top-k sampling
}
```

---

## 🛡️ Fallback Analysis System

When Ollama is unavailable, the system uses **intelligent rule-based analysis** that adapts to query intent.

### Intent Detection

Analyzes query keywords to determine focus:

| Intent | Keywords | Strategy |
|--------|----------|----------|
| **Retention** | churn, retention, leave, urgent | Churn prevention tactics |
| **Value** | value, clv, protect, best | VIP customer protection |
| **Risk** | risk, claims, underpriced | Risk management actions |
| **Growth** | upsell, growth, opportunity, cross-sell | Expansion strategies |
| **General** | (default) | Balanced comprehensive analysis |

### Fallback Response Templates

#### 1️⃣ **Retention Focus**

```markdown
#### 🚨 Retention Priority Analysis

This customer shows **{risk_level} churn risk** ({probability}%). 

**Key Risk Factors:**
- Claims history: {n_claims} claims (ratio: {ratio})
- Seniority: {years} years
- Channel: {channel}
- Renewal risk score: {score}

**Immediate Actions:**
1. Call within 48 hours - Personal outreach from senior agent
2. Review pricing - Current premium €{premium}, adequacy {adequacy}x
3. Loyalty incentives - Offer renewal discount or added benefits
4. Address service gaps - Review claims experience and satisfaction

**Expected Impact:** Reduce churn probability by 20-30%, protect €{clv} CLV
```

#### 2️⃣ **Value Focus**

```markdown
#### 💎 High-Value Customer Protection

This customer represents **€{clv} lifetime value** in the {tier} tier.

**Value Profile:**
- Premium: €{premium}/year
- Vehicle value: €{vehicle_value}
- Claims efficiency: {claims_probability}% probability
- Pricing adequacy: {adequacy}x (profitable)

**Protection Strategy:**
1. VIP treatment - Dedicated account manager
2. Proactive service - Annual policy review call
3. Exclusive benefits - Premium customer perks
4. Loyalty program - Long-term value recognition

**Expected Impact:** Increase retention 95%+, potential CLV growth 15-20% through upselling
```

#### 3️⃣ **Risk Focus**

```markdown
#### ⚠️ Risk & Pricing Assessment

This policy shows **{risk_level} claims risk** ({probability}% probability).

**Risk Indicators:**
- Expected claims cost: €{expected_cost}
- Current premium: €{premium}/year
- Pricing adequacy: {adequacy}x {status}
- Claims history: {n_claims} claims
- Vehicle type: {type}

**Risk Management Actions:**
1. {pricing_action} - {pricing_details}
2. Claims prevention - Safe driving tips, telematics discount offer
3. Coverage review - Ensure appropriate deductibles and limits
4. Monitoring - Flag for quarterly risk reassessment

**Expected Impact:** {impact}, reduce loss ratio
```

#### 4️⃣ **Growth Focus**

```markdown
#### 📈 Growth & Upsell Opportunities

This customer shows strong potential for portfolio expansion.

**Opportunity Profile:**
- Current premium: €{premium}/year
- CLV: €{clv} (room to grow)
- Seniority: {years} years (established relationship)
- Claims: {n_claims} (stable)
- Churn risk: {probability}% (low)

**Growth Strategies:**
1. Cross-sell - Home, life, or multi-vehicle insurance bundles
2. Premium upgrade - Enhanced coverage options
3. Family expansion - Household member policies
4. Commercial add-on - Business insurance if applicable

**Expected Impact:** 40-60% CLV increase, stronger customer relationship, improved retention
```

#### 5️⃣ **General Analysis**

```markdown
#### 📋 Customer Profile

**Risk Assessment:**
- Churn: {churn_prob}% ({churn_level})
- Claims: {claims_prob}% ({claims_level})
- Renewal risk: {renewal_score}

**Value Metrics:**
- CLV: €{clv} ({tier})
- Premium: €{premium}/year
- Pricing adequacy: {adequacy}x

**Policy Details:**
- Type: {type} | Area: {area}
- Channel: {channel}
- Seniority: {years} years
- Claims: {n_claims}

**Recommended Action:**
{priority} - {action}

{details}

**Impact:** {expected_impact} | **Timeline:** {timeline}
```

---

## 🔍 No Results Fallback

When search returns no matches:

```markdown
## ❌ No Matching Customers Found

**Try these search strategies:**
- Use broader criteria (e.g., 'high risk' instead of 'critical risk')
- Remove some filters to expand results
- Try quick start buttons for common searches
- Use specific attributes: 'urban', 'agent channel', 'high value'

**Popular queries:**
- "Show customers with churn risk above 50%"
- "Find PROTECT segment customers"
- "Display underpriced policies with high claims risk"
```

---

## 🎯 Quick Start Button Prompts

Pre-configured queries for common use cases:

### 1. 🚨 Urgent Retention Cases
```
"Show me customers who need immediate attention to prevent churn"
```
**Target:** Critical churn risk (>70%) + high CLV

### 2. 💎 High-Value Customers
```
"Find customers with high lifetime value that we should protect"
```
**Target:** PROTECT segment + CLV > €400

### 3. 📈 Growth Opportunities
```
"Show me customers ready for upselling or cross-selling"
```
**Target:** DEVELOP segment + low churn risk + stable claims

### 4. ⚠️ Risk Assessment
```
"Find customers with high claims risk and underpriced policies"
```
**Target:** Claims probability >50% + pricing adequacy <1.0

### 5. 🎯 New Customer Onboarding
```
"Show me customers in their first year who need engagement"
```
**Target:** Seniority <1 year + onboarding priority

---

## 💡 Example Natural Language Queries

### Retention Queries
- "Show me urban customers with high churn risk and good value"
- "Find customers who might leave in the next 3 months"
- "Urgent retention cases in the agent channel"
- "Critical churn risk customers paying high premiums"

### Value Queries
- "Who are my best customers that I should protect?"
- "Find PROTECT segment customers with rising CLV"
- "High-value customers showing any risk signals"
- "Top 10 customers by lifetime value"

### Risk Queries
- "Find underpriced policies with multiple claims in the last year"
- "Customers paying high premiums but showing low loyalty"
- "Policies with claims probability above 60%"
- "High-risk customers in rural areas"

### Growth Queries
- "Find growth opportunities in the broker channel"
- "Customers ready to upgrade their coverage"
- "Stable customers with upsell potential"
- "DEVELOP segment with long seniority"

### Segment-Specific
- "Show me all PROTECT segment customers"
- "EXIT segment customers worth re-evaluating"
- "MANAGE segment with surprisingly high CLV"
- "Urban vs rural customer risk comparison"

---

## 🔧 Technical Integration

### Loading RAG System

```python
@st.cache_resource
def load_enhanced_faiss():
    """Load RAG system with enhanced predictions"""
    from langchain_community.vectorstores import FAISS
    from langchain_community.embeddings import HuggingFaceEmbeddings
    
    # Try multiple locations
    possible_paths = [
        Path('project_structure/enhanced_faiss_index'),
        Path('enhanced_faiss_index')
    ]
    
    for path in possible_paths:
        if path.exists():
            embeddings = HuggingFaceEmbeddings(
                model_name="sentence-transformers/all-MiniLM-L6-v2"
            )
            faiss_db = FAISS.load_local(
                str(path),
                embeddings=embeddings,
                allow_dangerous_deserialization=True
            )
            return faiss_db, None
    
    return None, "Index directory not found"
```

### Query Flow

```
User Input
    ↓
Quick Start / Custom Query
    ↓
Optional Filters (segment, risk, max results)
    ↓
RAG Search → Find relevant customers
    ↓
Build Context (customer data + query)
    ↓
Try Ollama LLM
    ↓
Success? → Natural language response
    ↓
Failed? → Fallback analysis (intent-aware)
    ↓
Display Results + Customer Cards
    ↓
Save to Conversation History
```

---

## 📊 System Status Indicators

### RAG System
- ✅ **Online:** `RAG: 53,502 Customers`
- ❌ **Offline:** `RAG Offline` + error message

### AI Assistant
- ✅ **Online:** `AI Assistant Online`
- ⚠️ **Fallback:** `Smart Fallback Mode` + "Using rule-based analysis"

### Data
- 📊 **Always:** `{total:,} Total Customers`

---

## 🎨 UI/UX Enhancements

### Query Input Improvements

```python
st.text_area(
    "Describe what you're looking for:",
    placeholder="""💬 Examples:
• Show me urban customers with high churn risk and good value
• Find underpriced policies with multiple claims in the last year
• Who are my PROTECT segment customers that need attention?
• Customers paying high premiums but showing low loyalty
• Find growth opportunities in the broker channel

✨ Tip: Be specific about risk, value, location, or segment!""",
    help="🤖 Natural language search powered by RAG + AI. 
    I'll find relevant customers and provide actionable insights 
    tailored to your query."
)
```

---

## 🚀 Performance Metrics

| Metric | Ollama Mode | Fallback Mode |
|--------|-------------|---------------|
| **Response Time** | 5-15s | <1s |
| **Accuracy** | High (context-aware) | Good (rule-based) |
| **Personalization** | Excellent | Good |
| **Availability** | 90%+ | 100% |
| **Consistency** | Variable | Deterministic |

---

## ✅ Best Practices

### For Users
1. **Be specific** - Include risk levels, segments, or attributes
2. **Use natural language** - Write conversationally
3. **Start simple** - Try quick start buttons first
4. **Iterate** - Refine queries based on results
5. **Use filters** - Narrow results with optional filters

### For Developers
1. **Maintain prompt quality** - System prompt shapes all responses
2. **Monitor Ollama** - Track availability and response quality
3. **Update fallbacks** - Keep rule-based templates current
4. **Test intents** - Ensure keyword detection works
5. **Log queries** - Analyze common patterns for improvements

---

## 🔮 Future Enhancements

- [ ] Multi-turn conversations with context memory
- [ ] Personalized recommendations based on agent role
- [ ] A/B testing different prompts
- [ ] Fine-tuned insurance-specific LLM
- [ ] Voice input for hands-free queries
- [ ] Automated follow-up suggestions
- [ ] Integration with CRM actions

---

**Last Updated:** December 18, 2025  
**Version:** 2.1  
**Status:** Production-Ready
