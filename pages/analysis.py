# from core.model_features_loader import get_ready_asset
import streamlit as st
import pandas as pd
import plotly.express as px 

st.title("Analysis")

df = st.session_state.dataset
numerical_features = df.select_dtypes(include="number").columns.tolist()
categorical_features = df.select_dtypes(exclude="number").columns.tolist()

st.markdown("### Scatter Plot")
col1, col2, col3, col4 = st.columns(4)
with col1:
    x_axis = st.selectbox("X-axis", numerical_features, key="scatter_x_axis")
with col2:
    y_axis = st.selectbox("Y-axis", numerical_features, key="scatter_y_axis")
with col3:
    color = st.selectbox("Color", categorical_features, key="scatter_color")
with col4:
    opacity = st.slider("Opacity", min_value=0.0, max_value=1.0, key="scatter_opacity", step=0.1, value=0.5)
fig = px.scatter(df, x=x_axis, y=y_axis, color=color, opacity=opacity)
use_log_scale_x = st.checkbox("Logarithmic X-axis", key="x_scatter_log")
use_log_scale_y = st.checkbox("Logarithmic Y-axis", key="y_scatter_log")
if use_log_scale_x:
    fig.update_xaxes(type="log")
if use_log_scale_y:
    fig.update_yaxes(type="log")
st.plotly_chart(fig, use_container_width=True)

st.markdown("### Numerical Feature Distribution")
feature = st.selectbox("Feature", numerical_features, key="hist_x_axis_numerical")
fig = px.histogram(df, x=feature)
use_log_scale_y = st.checkbox("Logarithmic Y-axis", key="y_hist_log")
use_log_scale_x = st.checkbox("Logarithmic X-axis", key="x_hist_log")
if use_log_scale_y:
    fig.update_yaxes(type="log")
if use_log_scale_x:
    fig.update_xaxes(type="log")
st.plotly_chart(fig, use_container_width=True)

st.markdown("### Box Plot — Single Feature")
y_axis = st.selectbox("Y-axis", numerical_features, key="y_box_individual")
use_log_scale = st.checkbox("Logarithmic Y-axis", key="y_box_individual_log")
fig = px.box(df, y=y_axis)
if use_log_scale:
    fig.update_yaxes(type="log")
st.plotly_chart(fig, use_container_width=True)

st.markdown("### Box Plot — By Category")
col1, col2 = st.columns(2)
with col1:
    x_axis = st.selectbox("X-axis", categorical_features, key="x_box")
with col2:
    y_axis = st.selectbox("Y-axis", numerical_features, key="y_box")
use_log_scale_y = st.checkbox("Logarithmic Y-axis", key="y_box_log")
fig = px.box(df, x=x_axis, y=y_axis,color=x_axis)
if use_log_scale_y:
    fig.update_yaxes(type="log")
st.plotly_chart(fig, use_container_width=True)

st.markdown("### Correlation Heatmap")
correlation = df[numerical_features].corr()
fig = px.imshow(
    correlation,
    text_auto=".2f",
    color_continuous_scale="RdBu_r",
    zmin=-1,
    zmax=1,
    aspect="auto",
)
st.plotly_chart(fig, use_container_width=True)

st.markdown("### Category Counts")
feature = st.selectbox("Feature", categorical_features, key="hist_x_axis_categorical")
fig = px.histogram(df, x=feature)
use_log_scale_y = st.checkbox("Logarithmic Y-axis", key="hist_y_axis_categorical_log")
if use_log_scale_y:
    fig.update_yaxes(type="log")
st.plotly_chart(fig, use_container_width=True)

st.markdown("### Numerical Summary by Category")
col1, col2, col3 = st.columns(3)
with col1:
    x_axis = st.selectbox("Group by", categorical_features, key="bar_category")
with col2:
    y_axis = st.selectbox("Numerical feature", numerical_features, key="bar_feature")
with col3:
    measure = st.selectbox("Statistic", ['Mean', 'Median', 'Max', 'Min', 'Standard Deviation'], key="bar_statistic",)
aggregations = {
    "Mean": "mean",
    "Median": "median",
    "Max": "max",
    "Min": "min",
    "Standard Deviation": "std",
}
summary = (
    df.groupby(x_axis, dropna=False)[y_axis]
    .agg(aggregations[measure])
    .reset_index(name=measure)
)
fig = px.bar(
    summary,
    x=x_axis,
    y=measure,
    title=f"{measure} {y_axis} by {x_axis}",
)
use_log_scale_y = st.checkbox("Logarithmic Y-axis", key="bar_category_log")
if use_log_scale_y:
    fig.update_yaxes(type="log")
st.plotly_chart(fig, use_container_width=True)