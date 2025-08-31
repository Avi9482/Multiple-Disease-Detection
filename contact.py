import streamlit as st
import json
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
    def local_css(file_name):
        with open(file_name) as f:
            st.markdown(f"<style>{f.read()}</style>",unsafe_allow_html=True)
    local_css("D:/final year project/style.css")
    contact = load_lottiefile("lotties/contact.json") 
    with st.container():
        st.header("Get In Touch With Me!")
        st.write('##')
        contact_form = """
        <form action="https://formsubmit.co/purnimagudipadu@gmail.com" method="POST">
            <input type="hidden" name="_captcha" value="false">
            <input type="text" name="name" placeholder="Your name" required>
            <input type="email" name="email" placeholder="Your email" required>
            <textarea name="message" placeholder="Your message here" required></textarea>
            <button type="submit">Send</button>
        </form>
        """
        left_column,right_column=st.columns(2)
        with left_column:
            st.markdown(contact_form,unsafe_allow_html=True)
        with right_column:
            st_lottie(contact,speed=1,reverse=False,loop=True, quality="low",height=None,width=None,key=None,)