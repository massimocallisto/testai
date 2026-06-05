import os

import requests
import streamlit as st
from dotenv import load_dotenv


load_dotenv(".env", override=False)

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
OPENROUTER_MODEL = os.getenv("OPENROUTER_MODEL", "openai/gpt-4o-mini")
OPENROUTER_API_URL = "https://openrouter.ai/api/v1/chat/completions"


st.set_page_config(page_title="OpenRouter + Streamlit", layout="centered")
st.title("OpenRouter + Streamlit")
st.caption("Chiave API letta dal file .env")

if not OPENROUTER_API_KEY:
    st.warning("Aggiungi OPENROUTER_API_KEY nel file .env prima di avviare l'app.")
    st.stop()

prompt = st.text_area("Scrivi il tuo prompt", placeholder="Esempio: spiega la differenza tra AI e ML")

if st.button("Invia"):
    if not prompt.strip():
        st.warning("Inserisci un prompt valido.")
    else:
        try:
            with st.spinner("Sto interrogando OpenRouter..."):
                response = requests.post(
                    OPENROUTER_API_URL,
                    headers={
                        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
                        "Content-Type": "application/json",
                        "HTTP-Referer": "https://example.com",
                        "X-Title": "Streamlit OpenRouter App",
                    },
                    json={
                        "model": OPENROUTER_MODEL,
                        "messages": [{"role": "user", "content": prompt}],
                    },
                    timeout=60,
                )

            response.raise_for_status()
            data = response.json()
            answer = data["choices"][0]["message"]["content"]

            st.subheader("Risposta")
            st.write(answer)

        except requests.RequestException as exc:
            st.error(f"Errore nella richiesta a OpenRouter: {exc}")
        except KeyError as exc:
            st.error(f"Risposta inattesa da OpenRouter: {exc}")
