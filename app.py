import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from src.data_generator import generate_sensor_data, add_engineered_features
from src.model import QualityControlModel
from src.utils import generate_alert_message

st.set_page_config(page_title="Quality Control Dashboard", layout="wide")

st.title("🏭 Predictive Quality Control Dashboard")
st.markdown("*Predict defects before they happen*")

@st.cache_data
def load_data():
    df = generate_sensor_data(2000)
    df = add_engineered_features(df)
    return df

@st.cache_resource
def train_model():
    df = load_data()
    model = QualityControlModel()
    metrics = model.train(df)
    return model, metrics

df = load_data()
model, metrics = train_model()

col1, col2, col3, col4 = st.columns(4)
col1.metric("Accuracy", f"{metrics['accuracy']*100:.1f}%")
col2.metric("Precision", f"{metrics['precision']*100:.1f}%")
col3.metric("Recall", f"{metrics['recall']*100:.1f}%")
col4.metric("F1 Score", f"{metrics['f1']*100:.1f}%")

st.divider()

col_left, col_right = st.columns(2)

with col_left:
    st.subheader("📊 Sensor Readings Over Time")
    fig = px.line(df, x='timestamp', y=['temperature', 'pressure', 'vibration'],
                  title="Real-time Sensor Data")
    st.plotly_chart(fig, use_container_width=True)

with col_right:
    st.subheader("🎯 Defect Distribution")
    defect_counts = df['defect'].value_counts()
    fig = px.pie(values=defect_counts.values, names=['Pass', 'Defect'],
                 color_discrete_sequence=['#00CC96', '#EF553B'])
    st.plotly_chart(fig, use_container_width=True)

st.divider()

st.subheader("🔮 Live Predictions")
predictions, probabilities = model.predict(df)
df['defect_probability'] = probabilities
df['is_defect'] = (probabilities > 0.5).astype(int)

st.dataframe(
    df[['timestamp', 'temperature', 'pressure', 'vibration', 'defect_probability', 'is_defect']]
    .tail(20)
    .style.format({'defect_probability': '{:.2%}'})
    .background_gradient(subset=['defect_probability'], cmap='RdYlGn_r')
)

alert_msg = generate_alert_message(df.tail(100))
st.code(alert_msg, language=None)
