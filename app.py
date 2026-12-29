import os
import time
import streamlit as st
from google import genai
from google.genai import types

st.set_page_config(page_title="Jarves", page_icon="🤖")
st.title("🤖 Jarves")
st.caption("Converse com a inteligência artificial que eu criei!")

chave = os.environ.get("GEMINI_API_KEY") or st.secrets.get("GEMINI_API_KEY")
regras = "Você é o Jarves, um assistente bem-humorado e especialista em tecnologia. Responda de forma curta."

if "mensagens" not in st.session_state:
    st.session_state.mensagens = []

if "client" not in st.session_state:
    st.session_state.client = genai.Client(api_key=chave)
    st.session_state.chat = st.session_state.client.chats.create(
        model="gemini-3.5-flash-lite",
        config=types.GenerateContentConfig(system_instruction=regras)
    )

for msg in st.session_state.mensagens:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

if pergunta := st.chat_input("Digite sua mensagem para o Jarves..."):
    st.session_state.mensagens.append({"role": "user", "content": pergunta})
    with st.chat_message("user"):
        st.markdown(pergunta)

    with st.chat_message("assistant"):
        resposta_texto = "O servidor está muito ocupado agora. Tente mandar de novo!"
        for tentativa in range(3):
            try:
                resposta = st.session_state.chat.send_message(pergunta)
                resposta_texto = resposta.text
                break
            except Exception as erro:
                if "503" in str(erro) and tentativa < 2:
                    time.sleep(2)
                    continue
                resposta_texto = f"Erro: {erro}"
                break
        st.markdown(resposta_texto)
        st.session_state.mensagens.append({"role": "assistant", "content": resposta_texto})

