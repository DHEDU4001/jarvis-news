import streamlit as st
from groq import Groq

# Pulls the key securely from Streamlit's hidden vault
GROQ_API_KEY = st.secrets["GROQ_API_KEY"] 

# ... rest of your code stays exactly the same
def generate_summary(headline):
    """Uses Groq (Llama 3.1) to generate 3 punchy bullet points."""
    try:
        client = Groq(api_key=GROQ_API_KEY)
        
        prompt = f"Act as a news editor. Based ONLY on this headline, write exactly 3 very short, punchy bullet points summarizing what this story is likely about. Headline: {headline}"
        
        response = client.chat.completions.create(
            # UPDATED: Using the active, supported Llama 3.1 model
            model="llama-3.1-8b-instant", 
            messages=[
                {"role": "system", "content": "You are a concise, helpful news editor."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=150,
            temperature=0.3
        )
        
        text_response = response.choices[0].message.content
        bullets = [line.strip('* -') for line in text_response.split('\n') if line.strip()]
        
        return bullets[:3] if len(bullets) >= 3 else [text_response]
        
    except Exception as e:
        print(f"Groq Error: {e}")
        return ["🤖 AI Summary currently unavailable.", "Network or API error.", "Read the full story below."]