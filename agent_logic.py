import google.generativeai as genai
import streamlit as st

def plan_tasks(user_input):
    try:
        api_key = st.secrets["GEMINI_API_KEY"]
        
        genai.configure(api_key=api_key)
        
        model = genai.GenerativeModel('gemini-3-flash-preview')
        
        prompt = f"Sen profesyonel bir planlama asistanısın. Şu görevleri planla:\n\n{user_input}"
        
        response = model.generate_content(prompt)
        return response.text
        
    except Exception as e:
        # Eğer anahtar bulunamazsa veya bağlantı koparsa hata mesajı döner
        return f"Bağlantı Hatası: {str(e)}"