#!/bin/bash
# Production deployment script

set -e

echo "🚀 Deploying Movie Recommendation System to Production"
echo "===================================================="

# Check if running in production environment
if [ "$ENVIRONMENT" = "production" ]; then
    echo "📦 Production mode detected"
    
    # Install production dependencies only
    pip install --no-cache-dir -r requirements.txt
    
    # Optimize Python
    export PYTHONOPTIMIZE=1
    export PYTHONDONTWRITEBYTECODE=1
    
    # Set production port
    PORT=${PORT:-8501}
    
    echo "🌐 Starting application on port $PORT"
    
    # Run with production settings
    streamlit run app.py \
        --server.port=$PORT \
        --server.address=0.0.0.0 \
        --server.headless=true \
        --server.enableCORS=false \
        --server.enableXsrfProtection=false \
        --browser.gatherUsageStats=false
else
    echo "🛠️ Development mode"
    streamlit run app.py
fi
