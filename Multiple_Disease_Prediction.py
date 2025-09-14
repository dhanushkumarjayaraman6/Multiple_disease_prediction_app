# -*- coding: utf-8 -*-
"""
Created on Fri Jul 11 08:02:46 2025

@author: ELCOT
"""

import pickle
import streamlit as st
from streamlit_option_menu import option_menu

# loading the saved model

diabetes_model = pickle.load(
    open('diabetes_model.sav', 'rb'))

heart_disease_model = pickle.load(
    open('heart_model.sav', 'rb'))

# sidebar navigation

with st.sidebar:
    selected = option_menu('Multiple Disease Prediction System',
                           ['Diabetes Prediction',
                            'Heart Disease Prediction'],

                           icons=['activity', 'heart'],

                           default_index=0)

# Diabetes Prediction System

if (selected == 'Diabetes Prediction'):

    # page title
    st.title('Diabetes Prediction using ML')

    # getting the input_data from user
    # columns for input features

    col1, col2, col3 = st.columns(3)

    with col1:

        Pregnancies = st.number_input("Number of pregnancies")

    with col2:

        Glucose = st.number_input("Glucose Level")

    with col3:

        BloodPressure = st.number_input("Blood Pressure value")

    with col1:

        SkinThickness = st.number_input("Skin Thickness value")

    with col2:

        Insulin = st.number_input("Insulin Level")

    with col3:

        BMI = st.number_input("BMI value")

    with col1:

        DiabetesPedigreeFunction = st.number_input("Diabetes Pedigree Function")

    with col2:

        Age = st.number_input("Age")

    # code o prediction
    diab_diagnosis = ''

    # create a button for prediction
    if st.button('Diabetes Test Prediction'):
        diab_prediction = diabetes_model.predict(
            [[Pregnancies, Glucose, BloodPressure, SkinThickness, Insulin, BMI, DiabetesPedigreeFunction, Age]])

        if (diab_prediction[0] == 1):
            diab_diagnosis = 'The person is diabetes'
        else:
            diab_diagnosis = 'The person is Non diabetes'

    st.success(diab_diagnosis)

if (selected == 'Heart Disease Prediction'):

    # page title
    st.title('Heart Disease Prediction using ML')

    # getting the input_data from user
    # columns for input features

    col1, col2, col3 = st.columns(3)

    with col1:

        age = st.number_input("Age")

    with col2:

        sex = st.number_input("sex")

    with col3:

        cp = st.number_input("cp value")

    with col1:

        trestbps = st.number_input("trestbps value")

    with col2:

        chol = st.number_input("chol Level")

    with col3:

        fbs = st.number_input("fbs value")

    with col1:

        restegc = st.number_input("restegc level")

    with col2:

        thalach = st.number_input("thalach value")

    with col3:

        exang = st.number_input("exang value")

    with col1:

        oldpeak = st.number_input("oldpeak value")

    with col2:

        slope = st.number_input("slope Level")

    with col3:

        ca = st.number_input("ca value")

    with col1:

        thal = st.number_input("thal value")

    if st.button('Heart Test Prediction'):

        heart_prediction = heart_disease_model.predict(
            [[age, sex, cp, trestbps, chol, fbs, restecg, thalach, exang, oldpeak, slope, ca, thal, target]])

        heart_diagnosis = ''

        if (heart_prediction[0] == 1):
            heart_diagnosis = 'The person is diabetes'
        else:
            heart_diagnosis = 'The person is Non diabetes'

        st.success(heart_diagnosis)
