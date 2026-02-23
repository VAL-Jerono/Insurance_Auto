#!/bin/bash
# Quick Launch Script for Insurance Customer Success Platform

echo "🏢 Insurance Customer Success Platform - Quick Start"
echo "=========================================="
echo ""

# Check for MySQL and data
echo "🔍 Checking data sources..."
if mysql -u root -e "USE insurance; SELECT count(*) FROM model_predictions;" > /dev/null 2>&1; then
    COUNT=$(mysql -u root -N -e "USE insurance; SELECT count(*) FROM model_predictions;")
    echo "✅ MySQL Database connected: $COUNT predictions found"
elif [ -f "Automobile/model_outputs/rag_model_predictions.csv" ]; then
    DATA_PATH="Automobile/model_outputs/rag_model_predictions.csv"
    echo "✅ CSV Fallback found: $(wc -l < $DATA_PATH) customers"
else
    echo "⚠️  No data found in MySQL or CSV."
    echo "   Running data export pipeline..."
    python Automobile/scripts/database/export_predictions_to_sql.py
fi

# Check for RAG index
if [ -d "Automobile/enhanced_faiss_index" ]; then
    echo "✅ RAG system available: Smart Search enabled"
else
    echo "⚠️  RAG system not found: Smart Search will be disabled"
fi

echo ""
echo "🚀 Launching Streamlit app..."
echo ""

# Launch app
streamlit run Automobile/app.py

# Note: App will open automatically in your default browser
# Access at: http://localhost:8501
