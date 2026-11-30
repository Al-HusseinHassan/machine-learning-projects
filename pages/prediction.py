import streamlit as st
import pandas as pd
from core.model_features_loader import get_ready_asset

st.title("Prediction")


best_model = st.session_state.best_model
features_types = st.session_state.features_types

if best_model is None:
    st.write("No Model Detected For This Dataset")
    st.stop()    

if features_types is None:
    st.write("No Features Detected For This Dataset")
    st.stop() 

for feature, itstype in features_types.items():
    if itstype == 'int64':
        st.session_state.features_input[feature] = st.number_input(feature, step = 1)
    elif itstype == 'float64':
        st.session_state.features_input[feature] = st.number_input(feature, step = 0.01)
    elif itstype == 'bool':
        st.session_state.features_input[feature] = st.selectbox(feature, [True, False])
    else:
        st.session_state.features_input[feature] = st.selectbox(feature, itstype)


if st.button("Predict"):
    with st.spinner("Predicting ..."):
        features = pd.DataFrame([st.session_state.features_input])
        prediction = best_model.predict(features)
        st.write("Prediction: ", prediction[0])