import streamlit as st


st.set_page_config(page_title="Hello Streamlit", layout="centered")


st.title("Hello Streamlit — minimal")
st.write("This is a paragraph rendered by Streamlit.")


if st.button("Click me"):
    st.info("Button clicked — good job, human.")    
    st.write("This is a paragraph rendered by Streamlit.")
    st.write("This is a paragraph rendered by Streamlit.") 
    st.write("This is a paragraph rendered by Streamlit.") 