import streamlit as st
import platform
import psutil
import os

st.set_page_config(
    page_title="Hello Infra",
    page_icon="🖥️",
    layout="wide"
)

st.title("Hello Infra")
st.subheader("Hello World + Infrastructure Monitor")

st.success("Hello World! Application is running the code is from here https://github.com/priandoyo/infrastructure")

st.header("Infrastructure Information")

col1, col2, col3 = st.columns(3)

col1.metric("CPU Cores", psutil.cpu_count())
col2.metric("Memory", f"{psutil.virtual_memory().total / (1024**3):.2f} GB")
col3.metric("Disk Usage", f"{psutil.disk_usage('/').percent}%")

st.subheader("System Information")

info = {
    "Operating System": platform.system(),
    "OS Version": platform.release(),
    "Architecture": platform.machine(),
    "Python Version": platform.python_version(),
    "Hostname": platform.node(),
    "Working Directory": os.getcwd()
}

st.table(info)
