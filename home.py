import json
from PIL import Image
import streamlit as st
import requests
from streamlit_lottie import st_lottie 

def app():
    def load_lottieurl(url):
      r=requests.get(url)
      if r.status_code!=200:
        return None
      return r.json()
    def load_lottiefile(filepath: str):
      with open(filepath, "r") as f:
        return json.load(f)
    def resize(file_name):
      file_name=file_name.resize((400,400))
      return file_name

    heart = load_lottiefile("lotties/heart.json") 
    heartdisease=Image.open("Images/heart.jpg") 
    heartdisease=resize(heartdisease)  
    diabetes=Image.open("Images/diabetes.jpg")
    
    breastcancer=Image.open("Images/b.jpg")
    breastcancer=resize(breastcancer)
    parkinson=Image.open("Images/parkinson.jpg")
    braintumor=Image.open("Images/braintumor.jpeg")
    skincancer=Image.open("Images/skincancer.jpg")
    col1,col2=st.columns([3,1])
    with col1:
      st.subheader("Now a days people face various diseases due to the state of the environment and their living habits. The prediction of the disease in the early phase thus becomes an important task. The primary goal is to develop a robust system capable of detecting diseases with a interactive user interface.")
    
    with col2:
      st_lottie(heart,speed=1,reverse=False,loop=True, quality="low",height=200,width=200,key=None,)
    st.write("---")
    st.markdown("<h2 style='text-align:center; color: white;'>Disease</h2>",unsafe_allow_html=True)
    col1,col2,col3,col4=st.columns(4)
    with col1:
      st.markdown("### Heart Disease")
      st.image(heartdisease)
    with col2:
      st.markdown("### Diabetes Disease")
      st.image(resize(diabetes))
    with col3:
      st.markdown("### Breast Cancer")
      st.image(breastcancer)
    with col4:
      st.markdown("### Parkinson Disease")
      st.image(resize(parkinson))
    col1,col2,col3,col4=st.columns(4)
    with col1:
      st.empty()
    with col2:
      st.markdown("### BRAIN TUMOR")
      st.image(resize(braintumor))
    with col3:
      st.markdown("### SKIN CANCER")
      st.image(resize(skincancer))
    with col4:
      st.empty()
    st.write('---')
    st.markdown("<h2>Machine Learning</h2>",unsafe_allow_html=True)
    st.markdown('###### Machine learning is programming computers to optimize a performance criterion using example data or past experience. We have a model defined up to some parameters, and learning is the execution of a computer program to optimize the parameters of the model using the training data or past experience. The model may be predictive to make predictions in the future, or descriptive to gain knowledge from data. ')
    st.markdown('######    Machine learning is a subfield of artificial intelligence that involves the development of algorithms and statistical models that enable computers to improve their performance in tasks through experience. These algorithms and models are designed to learn from data and make predictions or decisions without explicit instructions. There are several types of machine learning, including supervised learning, unsupervised learning, and reinforcement learning. Supervised learning involves training a model on labeled data, while unsupervised learning involves training a model on unlabeled data. Reinforcement learning involves training a model through trial and error. Machine learning is used in a wide variety of applications, including image and speech recognition, natural language processing, and recommender systems.')
    st.write('---')
    st.markdown("<h2>Deep Learning</h2>",unsafe_allow_html=True)
    st.markdown('###### Deep learning is the branch of machine learning which is based on artificial neural network architecture. An artificial neural network or ANN uses layers of interconnected nodes called neurons that work together to process and learn from the input data.')
    st.markdown('###### In a fully connected Deep neural network, there is an input layer and one or more hidden layers connected one after the other. Each neuron receives input from the previous layer neurons or the input layer. The output of one neuron becomes the input to other neurons in the next layer of the network, and this process continues until the final layer produces the output of the network. The layers of the neural network transform the input data through a series of nonlinear transformations, allowing the network to learn complex representations of the input data.')