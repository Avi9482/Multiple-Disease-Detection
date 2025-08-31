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
    model=pickle.load(open('heartdisease.sav','rb'))
    with st.container():
       
        col1,col2,col3,=st.columns([1,2,1])
        with col1:
            st.empty()
        with col2:
            Name=st.text_input("Full Name")
            col1,col2=st.columns(2)
            with col1:
                Email=st.text_input("Email")
            with col2:
                age=st.text_input("Age")
               
            col1,col2=st.columns(2)
            with col1:
                sex=st.text_input("Gender")
                rest=st.text_input("Resting blood pressure",value="130")
                bloodsugar=st.text_input("Fasting blood sugar",value="0")
                maxheartrate=st.text_input("Max heart rate",value="109")
                oldpeak=st.text_input("Oldpeak",value="2.4")
                vessel=st.text_input("Major vessels",value="3")
                
            with col2:
                chestpaintype=st.text_input("Chest pain type",value="4")
                serumcholestoral=st.text_input("Serum cholestoral",value="322")
                electrocardiographic=st.text_input("Electrocardiographic results",value="2")
                angina=st.text_input("Exercise indced angina",value="0")
                St=st.text_input("ST Segment",value="2")
                thal=st.text_input("Thalassemia",value="3")
            if sex=="Female":
                sex=0
            else:
                sex=1
            Result=""
            with st.container():
                if st.button("Get Results"):
                    Result=predict([age,sex,chestpaintype,rest,serumcholestoral,bloodsugar,electrocardiographic,maxheartrate,angina,oldpeak,St,vessel,thal])
                    if Result==1:
                        st.write("The Person Has Heart Disease")
                    else:
                        st.write("The Person is Normal")


        with col3:
            st.empty()