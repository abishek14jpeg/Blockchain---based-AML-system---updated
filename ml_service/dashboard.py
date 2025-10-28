#!/usr/bin/env python3
"""
Pattern Visualization Dashboard for Blockchain AML System
Creates interactive visualizations of AML patterns and model results
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import requests
import json
from datetime import datetime, timedelta
import time

st.set_page_config(
    page_title="Blockchain AML Pattern Dashboard",
    page_icon="🔗",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
.main-header {
    font-size: 2.5rem;
    font-weight: bold;
    color: #1f77b4;
    text-align: center;
    margin-bottom: 2rem;
}
.metric-card {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    padding: 1rem;
    border-radius: 10px;
    color: white;
    text-align: center;
    margin: 0.5rem;
}
.status-good {
    color: #28a745;
    font-weight: bold;
}
.status-warning {
    color: #ffc107;
    font-weight: bold;
}
.status-danger {
    color: #dc3545;
    font-weight: bold;
}
</style>
""", unsafe_allow_html=True)

def check_ml_service():
    """Check if ML service is running"""
    try:
        response = requests.get("http://127.0.0.1:8000/health", timeout=5)
        return response.status_code == 200
    except:
        return False

def get_model_stats():
    """Get model statistics from ML service"""
    try:
        response = requests.get("http://127.0.0.1:8000/models/stats", timeout=5)
        if response.status_code == 200:
            return response.json()
        return None
    except:
        return None

def generate_pattern_data():
    """Generate sample pattern detection data"""
    np.random.seed(42)
    
    # Generate time series data
    dates = pd.date_range(start='2024-01-01', end='2024-01-31', freq='H')
    
    data = []
    for date in dates:
        # Simulate higher illicit activity during certain hours
        hour = date.hour
        base_illicit_rate = 0.05  # 5% base rate
        
        if hour in [2, 3, 4, 22, 23]:  # Suspicious hours
            illicit_rate = base_illicit_rate * 3
        else:
            illicit_rate = base_illicit_rate
        
        # Generate transactions for this hour
        num_transactions = np.random.poisson(50)
        illicit_count = np.random.binomial(num_transactions, illicit_rate)
        
        data.append({
            'timestamp': date,
            'total_transactions': num_transactions,
            'illicit_transactions': illicit_count,
            'illicit_rate': illicit_count / max(num_transactions, 1),
            'hour': hour,
            'day': date.day,
            'weekday': date.dayofweek
        })
    
    return pd.DataFrame(data)

def create_pattern_visualizations(df):
    """Create pattern detection visualizations"""
    
    # 1. Time series of illicit activity
    fig_timeseries = px.line(
        df, 
        x='timestamp', 
        y='illicit_rate',
        title='Illicit Transaction Rate Over Time',
        labels={'illicit_rate': 'Illicit Rate', 'timestamp': 'Time'}
    )
    fig_timeseries.update_layout(height=400)
    
    # 2. Heatmap by hour and day
    pivot_data = df.pivot_table(
        values='illicit_rate', 
        index='hour', 
        columns='day', 
        aggfunc='mean'
    )
    
    fig_heatmap = px.imshow(
        pivot_data,
        title='Illicit Activity Heatmap (Hour vs Day)',
        labels={'x': 'Day of Month', 'y': 'Hour of Day', 'color': 'Illicit Rate'},
        color_continuous_scale='Reds'
    )
    fig_heatmap.update_layout(height=500)
    
    # 3. Distribution by hour
    hourly_stats = df.groupby('hour')['illicit_rate'].agg(['mean', 'std']).reset_index()
    
    fig_hourly = px.bar(
        hourly_stats, 
        x='hour', 
        y='mean',
        title='Average Illicit Rate by Hour of Day',
        labels={'mean': 'Average Illicit Rate', 'hour': 'Hour of Day'}
    )
    fig_hourly.update_layout(height=400)
    
    # 4. Network analysis simulation
    network_data = {
        'node': ['Address_' + str(i) for i in range(20)],
        'risk_score': np.random.beta(2, 5, 20),  # Most addresses low risk
        'transaction_count': np.random.poisson(10, 20),
        'total_volume': np.random.lognormal(5, 1, 20)
    }
    network_df = pd.DataFrame(network_data)
    
    fig_network = px.scatter(
        network_df,
        x='transaction_count',
        y='total_volume',
        size='risk_score',
        color='risk_score',
        hover_data=['node'],
        title='Address Risk Analysis',
        labels={
            'transaction_count': 'Transaction Count',
            'total_volume': 'Total Volume',
            'risk_score': 'Risk Score'
        },
        color_continuous_scale='Reds'
    )
    fig_network.update_layout(height=500)
    
    return fig_timeseries, fig_heatmap, fig_hourly, fig_network

def main():
    st.markdown('<h1 class="main-header">🔗 Blockchain AML Pattern Dashboard</h1>', unsafe_allow_html=True)
    
    # Check ML service status
    ml_service_status = check_ml_service()
    
    # Sidebar
    st.sidebar.title("🎛️ Dashboard Controls")
    
    # Service status
    st.sidebar.subheader("Service Status")
    if ml_service_status:
        st.sidebar.markdown('<p class="status-good">✅ ML Service: Online</p>', unsafe_allow_html=True)
    else:
        st.sidebar.markdown('<p class="status-danger">❌ ML Service: Offline</p>', unsafe_allow_html=True)
    
    # Auto-refresh option
    auto_refresh = st.sidebar.checkbox("Auto Refresh (30s)", value=False)
    if auto_refresh:
        time.sleep(30)
        st.experimental_rerun()
    
    # Manual refresh button
    if st.sidebar.button("🔄 Refresh Data"):
        st.experimental_rerun()
    
    # Main content
    if ml_service_status:
        # Get model stats
        model_stats = get_model_stats()
        
        if model_stats:
            st.subheader("📊 Model Performance")
            
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                st.metric(
                    label="Random Forest Accuracy",
                    value=f"{model_stats.get('rf_accuracy', 0):.3f}",
                    delta=f"+{model_stats.get('rf_accuracy', 0) - 0.8:.3f}" if model_stats.get('rf_accuracy', 0) > 0.8 else None
                )
            
            with col2:
                st.metric(
                    label="Isolation Forest Accuracy", 
                    value=f"{model_stats.get('iso_accuracy', 0):.3f}",
                    delta=f"+{model_stats.get('iso_accuracy', 0) - 0.7:.3f}" if model_stats.get('iso_accuracy', 0) > 0.7 else None
                )
            
            with col3:
                st.metric(
                    label="Training Samples",
                    value=f"{model_stats.get('training_samples', 0):,}"
                )
            
            with col4:
                st.metric(
                    label="Test Samples",
                    value=f"{model_stats.get('test_samples', 0):,}"
                )
        
        # Pattern Analysis Section
        st.subheader("🔍 Pattern Analysis")
        
        # Generate and display pattern data
        pattern_df = generate_pattern_data()
        
        # Create visualizations
        fig_ts, fig_hm, fig_hourly, fig_network = create_pattern_visualizations(pattern_df)
        
        # Display visualizations
        st.plotly_chart(fig_ts, use_container_width=True)
        
        col1, col2 = st.columns(2)
        with col1:
            st.plotly_chart(fig_hourly, use_container_width=True)
        with col2:
            st.plotly_chart(fig_network, use_container_width=True)
        
        st.plotly_chart(fig_hm, use_container_width=True)
        
        # Live Prediction Section
        st.subheader("🎯 Live Prediction Testing")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.write("**Test Transaction Parameters:**")
            amount = st.number_input("Amount", value=1000.0, min_value=0.0)
            frequency = st.number_input("24h Frequency", value=5, min_value=0)
            counterparties = st.number_input("Unique Counterparties", value=3, min_value=0)
            hour = st.slider("Hour of Day", 0, 23, 12)
            gas_price = st.number_input("Gas Price", value=20.0, min_value=0.0)
            is_contract = st.checkbox("Is Contract", value=False)
            account_age = st.number_input("Account Age (days)", value=365, min_value=0)
            balance = st.number_input("Account Balance", value=10000.0, min_value=0.0)
        
        with col2:
            if st.button("🔮 Predict Transaction"):
                try:
                    prediction_data = {
                        "amount": amount,
                        "frequency_24h": frequency,
                        "unique_counterparties": counterparties,
                        "hour_of_day": hour,
                        "gas_price": gas_price,
                        "is_contract": 1 if is_contract else 0,
                        "account_age_days": account_age,
                        "balance": balance
                    }
                    
                    response = requests.post(
                        "http://127.0.0.1:8000/predict",
                        json=prediction_data,
                        timeout=10
                    )
                    
                    if response.status_code == 200:
                        result = response.json()
                        
                        prediction = result['prediction']
                        risk_score = result['risk_score']
                        confidence = result['confidence']
                        
                        if prediction == 1:
                            st.error(f"🚨 **ILLICIT TRANSACTION DETECTED**")
                            st.error(f"Risk Score: {risk_score:.3f}")
                        else:
                            st.success(f"✅ **NORMAL TRANSACTION**")
                            st.success(f"Risk Score: {risk_score:.3f}")
                        
                        st.write(f"**Confidence:** {confidence:.3f}")
                        
                        # Show detailed results
                        with st.expander("Detailed Results"):
                            st.json(result)
                    else:
                        st.error(f"Prediction failed: {response.status_code}")
                        
                except Exception as e:
                    st.error(f"Error making prediction: {e}")
        
        # Recent Activity Summary
        st.subheader("📈 Recent Activity Summary")
        
        # Calculate summary stats
        total_transactions = pattern_df['total_transactions'].sum()
        total_illicit = pattern_df['illicit_transactions'].sum()
        avg_illicit_rate = pattern_df['illicit_rate'].mean()
        peak_hour = pattern_df.groupby('hour')['illicit_rate'].mean().idxmax()
        
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Total Transactions", f"{total_transactions:,}")
        with col2:
            st.metric("Illicit Detected", f"{total_illicit:,}")
        with col3:
            st.metric("Average Illicit Rate", f"{avg_illicit_rate:.1%}")
        with col4:
            st.metric("Peak Risk Hour", f"{peak_hour}:00")
        
    else:
        st.error("❌ ML Service is not running. Please start the ML service first.")
        st.info("Run: `python ml_service/app.py` to start the ML service.")
        
        # Show placeholder visualizations
        st.subheader("📊 Demo Visualizations (ML Service Offline)")
        pattern_df = generate_pattern_data()
        fig_ts, fig_hm, fig_hourly, fig_network = create_pattern_visualizations(pattern_df)
        st.plotly_chart(fig_ts, use_container_width=True)
    
    # Footer
    st.markdown("---")
    st.markdown(
        "**Blockchain AML Detection System** | "
        f"Last Updated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')} | "
        "ML Service: http://127.0.0.1:8000 | "
        "Dashboard: http://127.0.0.1:8501"
    )

if __name__ == "__main__":
    main()