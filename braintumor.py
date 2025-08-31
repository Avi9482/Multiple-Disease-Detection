import streamlit as st
import tensorflow as tf
from PIL import Image, ImageOps
import cv2
import numpy as np
from tensorflow import keras
from keras.applications.resnet50 import preprocess_input
from keras.applications.resnet50 import ResNet50
def app():
    @st.cache_data
    
    
    def load_image(image_file):
        img=Image.open(image_file)
        return img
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
    classes=['no_tumor', 'tumor']
    model=tf.keras.models.load_model('Brain_resnet.h5')
    image_file=st.file_uploader("upload image",type=['jpg','png'])
    if image_file is not None:
        col1,col2,col3=st.columns([1,3,1])
        with col1:
            st.empty()
        with col2:
            file_details={"FileName":image_file.name,"FileType":image_file.type}
            st.write(file_details)
            img=load_image(image_file)
            new_img=img.resize((100,100))
            st.image(new_img)
            x = np.expand_dims(new_img, axis=0)
            x = preprocess_input(x)
            result=model.predict(x)
            pp=(result*100).astype('int')
            pp=list(pp[0])
            index=pp.index(max(pp))
            st.write(index)
            st.write(classes[index])
        with col3:
            st.empty()
    