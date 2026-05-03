import google.generativeai as genai

def plan_tasks(user_input):
    api_key = "AIzaSyAaC0_gFYS1wcSuL-aQqi08xgoIsSPLR_A"
    
    try:
        genai.configure(api_key=api_key)
        
        model = genai.GenerativeModel('gemini-3-flash-preview')
        
        prompt = f"Sen profesyonel bir planlama asistanısın. Şu görevleri planla:\n\n{user_input}"
        
        response = model.generate_content(prompt)
        return response.text
        
    except Exception as e:
        # Hata mesajını temizle ve kullanıcıya göster
        return f"Bağlantı Hatası: {str(e)}"