import streamlit as st
import numpy as np
import pickle
def app():
    page_bg_img=f"""
    <style>
       [data-testid="stAppViewContainer"] > .main {{
background-image: url("");
background-size: cover;
background-position: top left;
background-repeat: no-repeat;
background-attachment: local;

}}
     [data-testid="stMarkdownContainer"] > .main{{
     color:back;
     }}

    <style>
    """
    st.markdown(page_bg_img,unsafe_allow_html=True)
    def predict(input_data):
        data=np.array(input_data,dtype = float)
        data_reshape=data.reshape(1,-1)
        prediction=model.predict(data_reshape)
        return prediction
    model=pickle.load(open('diabetesdisease.sav','rb'))
    with st.container():
       
        col1,col2,col3,=st.columns([1,2,1])
        with col1:
            st.empty()
        with col2:
            Name=st.text_input("Full Name")
            Email=st.text_input("Email")
            Genders=st.text_input("Gender")
            col1,col2=st.columns(2)
            with col1:
                Age=st.text_input("Age")
                Glucose=st.text_input("Glucose",value="85")
                Skinthinckness=st.text_input('SkinThinckness',value="29")
                BMI=st.text_input(" Body Mass Index(BMI)")
            
            with col2:
                Pregnancies=st.text_input("Number of Pragnacies",value="1")
                BloodPressure=st.text_input('BloodPressure',value="66")
                Insulin=st.text_input("Insulin",value="0")
                Diabetespedigreefunction=st.text_input("Diabetes pedigress function",value="0.627")
            with st.container():
                def page_home():
                    st.title("BMI")
    
                    if st.button("Calculate"):
                        session_state.page = "Page 2"

                def page_two():
                    st.title("BMI Calculator")
                    def calculate_bmi(weight, height):
                        bmi = weight / (height ** 2)
                        return bmi
                    
    
                    weight = st.number_input("Enter your weight (kg)")
                    height = st.number_input("Enter your height (m)")
                    if st.button("Calculate"):
                        st.write(calculate_bmi(weight, height))
                    
                    if st.button("Go back"):
                        session_state.page = "BMI"

            # Initialize session state
                session_state = st.session_state
                if 'page' not in session_state:
                    session_state.page = "BMI"

                # Main app
                if session_state.page == "BMI":
                    page_home()
                elif session_state.page == "Page 2":
                    page_two()
            Result=''
            if st.button("Get Results"):
                Result=predict([Pregnancies,Glucose,BloodPressure,Skinthinckness,Insulin,BMI,Diabetespedigreefunction,Age])
                if Result==1:
                    st.write("The Person Has Diabetes ")
                else:
                    st.write("The Person is normal ")
        with col3:
            st.empty()
        
        
            
            
                
    
    
    
    
    
    
    
    
    

    
        
    

        
        
        
        
       