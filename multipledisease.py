import streamlit as st
import numpy as np
import pickle


def app():
    
    def predict(input_data):
        data=np.array(input_data,dtype = float)
        data_reshape=data.reshape(1,-1)
        prediction=model.predict(data_reshape)
        arr=prediction
        value = arr[0]
        return value
        
    model=pickle.load(open('multiplediease.sav','rb'))
    with st.container():
        option1=['itching', 'skin_rash', 'nodal_skin_eruptions', 'continuous_sneezing',
       'shivering', 'chills', 'joint_pain', 'stomach_pain', 'acidity',
       'ulcers_on_tongue', 'muscle_wasting', 'vomiting', 'burning_micturition',
       'spotting_ urination', 'fatigue', 'weight_loss', 'restlessness',
       'lethargy', 'patches_in_throat', 'irregular_sugar_level', 'cough',
       'high_fever', 'breathlessness', 'sweating', 'indigestion', 'headache',
       'yellowish_skin', 'dark_urine', 'nausea', 'loss_of_appetite',
       'pain_behind_the_eyes', 'back_pain', 'constipation', 'abdominal_pain',
       'diarrhoea', 'mild_fever', 'swelled_lymph_nodes', 'malaise',
       'blurred_and_distorted_vision', 'phlegm', 'throat_irritation',
       'redness_of_eyes', 'sinus_pressure', 'runny_nose', 'congestion',
       'chest_pain', 'fast_heart_rate', 'obesity', 'excessive_hunger',
       'extra_marital_contacts', 'stiff_neck', 'loss_of_smell',
       'toxic_look_(typhos)', 'depression', 'irritability', 'muscle_pain',
       'red_spots_over_body', 'belly_pain', 'dischromic _patches',
       'watering_from_eyes', 'increased_appetite', 'polyuria', 'rusty_sputum',
       'visual_disturbances']
        col1,col2,col3,=st.columns([1,2,1])
        with col1:
            st.empty()
        with col2:
            max_selections=4

            selected_symptoms = st.multiselect("Select Symptoms", option1)
            if len(selected_symptoms) <= max_selections:
                st.warning(f"You should select atleast {max_selections} symptoms.")
            selected_symptoms = selected_symptoms[:max_selections] 
            other_symptom_values = {symptom: 1 if symptom in selected_symptoms else 0 for symptom in option1}
            values_list = list(other_symptom_values.values())
        
            Result=""
            with st.container():
                if st.button("Get Results"):
                    Result=predict(values_list)
                    st.write(Result)

        with col3:
            st.empty()