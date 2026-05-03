import streamlit as st
from agent_logic import plan_tasks

st.set_page_config(page_title="AI Planner", page_icon="📅")

st.title("📅 AI Kişisel Planlama Asistanı")

user_input = st.text_area("Bugün neler yapacaksın?", placeholder="Örn: Raporu bitir, spor yap, 3 sayfa kitap oku...")

if st.button("Planımı Hazırla"):
    if user_input:
        with st.spinner("Asistanın düşünüyor..."):
            result = plan_tasks(user_input)
            st.markdown("---")
            st.markdown(result)
    else:
        st.warning("Lütfen bir görev listesi girin.")