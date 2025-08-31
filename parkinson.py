import streamlit as st
import numpy as np
from sklearn.preprocessing import StandardScaler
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
    def prediction(input_data):
      
        
        data=np.array(input_data,dtype = float)
        data_reshape=data.reshape(1,-1)
        prediction=model.predict(data_reshape)
        return prediction
        
        
    model=pickle.load(open('Parkinson_modelF.sav','rb'))
    with st.container():
       
        col1,col2,col3,=st.columns([1,2,1])
        with col1:
            st.empty()
        with col2:
            Name=st.text_input("Full Name")
            Email=st.text_input("Email")
            col1,col2=st.columns(2)
            with col1:
                MDVPShimmer=st.text_input("MDVPShimmer",value="0.01752")
                ShimmerAPQ3=st.text_input("ShimmerAPQ3",value="0.01035")
                MDVPPPQ=st.text_input("MDVPPPQ",value="0.01133")
                spread1=st.text_input("spread",value="-7.31055") 
               
            with col2:  
                 
               MDVPShimmerdB=st.text_input("MDVPShimmerdb",value="0.164")
               ShimmerAPQ5=st.text_input("ShimmerAPQ5",value="0.01024")
               ShimmerDDA=st.text_input("ShimmerDDA",value="0.03104")
               PPE=st.text_input("PPE",value="0.095032")

            
            Result=""
            with st.container():
                if st.button("Get Results"):
                    Result=prediction([MDVPShimmer,MDVPShimmerdB,ShimmerAPQ3, ShimmerAPQ5,MDVPPPQ,ShimmerDDA,spread1,PPE])
                    if Result==1:
                        st.write("The Person has parkinson disease")
                        
                    else:
                        st.write("The Person is healthy doesn't have any parkinson disease")


        with col3:
            st.empty()