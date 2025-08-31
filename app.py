import streamlit as st
from streamlit_option_menu import option_menu
import contact, home,diabetes, breastcancer,heartdisease,parkinson,braintumor,skincancer,multipledisease
st.set_page_config(page_title="Healthcare",layout="wide")
st.title("HealthCare - Disease Detection")
class MultiApp:
    def __inti__(self):
        self.apps=[]
    def add_app(self,title,function):
        self.apps.append({
            "title":title,
            "function":function
        })
    page_style="""
    <style>
    ul.nav.nav-pills.mb-auto.nav-justified {
    font-size: 7px;
    border-spacing: 1px;
    }


    </style>
    """
    st.markdown(page_style,unsafe_allow_html=True)
    def run():
        
        selected=option_menu(
            menu_title=None,
            options=['HOME','CONTACT','DIABETES','BREAST CANCER','HEART DISEASE','PARKINSON','BRAIN TUMOR','SKIN CANCER',"COMMON DISEASES"],
            icons=["house","book"],
            menu_icon=None,
            default_index=0,
    
            orientation="horizontal",
                )
        if selected == "HOME":
            home.app()
        if selected == "DIABETES":
            diabetes.app()
        if selected == "BREAST CANCER":
            breastcancer.app()
        if selected == "HEART DISEASE":
            heartdisease.app()
        if selected == "PARKINSON":
            parkinson.app()
        if selected == "BRAIN TUMOR":
            braintumor.app()
        if selected == "CONTACT":
            contact.app()
        if selected == "SKIN CANCER":
            skincancer.app()
        if selected == "COMMON DISEASES":
            multipledisease.app()
    run()   
        



