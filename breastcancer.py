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
    model=pickle.load(open('BreastCancer.sav','rb'))
    with st.container():
       
        col1,col2,col3,=st.columns([1,2,1])
        with col1:
            st.empty()
        with col2:
            Name=st.text_input("Full Name")
            Email=st.text_input("Email")
        
            col1,col2=st.columns(2)
            with col1:
                Genders=st.text_input("Gender")
                perimetermean=st.text_input("Perimeter Mean",value="122.80")
                concavitymean=st.text_input("Concavity Mean",value="0.30010")
            
            
            with col2:    
                radiusmean=st.text_input("Radius Mean",value="17.99")
                Areamean=st.text_input("Area Mean",value="1001.0")
                concavepointsmean=st.text_input("Concave Points Mean",value="0.14710")
            Result=""
            with st.container():
                if st.button("Get Results"):
                    Result=predict([radiusmean,perimetermean,Areamean,concavitymean,concavepointsmean])
                    if Result==1:
                        st.write("The Person is Normal")
                    else:
                        st.write("The Person Has Breast Cancer")


        with col3:
            st.empty()
    
    
        
            
            
                
         
                

        
    
            

    