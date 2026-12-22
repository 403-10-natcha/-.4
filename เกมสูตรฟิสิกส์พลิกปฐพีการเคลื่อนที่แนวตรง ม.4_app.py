
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="เกมสูตรฟิสิกส์พลิกปฐพี",
    page_icon="🐱",
    layout="wide"
)

st.title("🐾 เกมสูตรฟิสิกส์พลิกปฐพี")
st.caption("การเคลื่อนที่แนวตรง ม.4")

with open("index.html", "r", encoding="utf-8") as file:
    html_code = file.read()

components.html(
    html_code,
    height=900,
    scrolling=True
)
