import os
import streamlit as st
from bedrock_client import invoke_model

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="AWS Cert Assistant",
    page_icon="☁️",
    layout="centered",
)

# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.title("☁️ AWS Cert Assistant")
    st.markdown(
        """
        **Especialidades:**
        - AWS AI Practitioner (AIF-C01)
        - AWS Cloud Practitioner (CLF-C02)
        - Generative AI en AWS

        ---
        **Modelo activo:**
        """
    )
    st.code(os.environ.get("MODEL_ID", "no configurado"), language="text")
    st.markdown("---")
    st.markdown(
        """
        **Ejemplos de preguntas:**
        - ¿Qué es RAG y cómo se usa en AWS Bedrock?
        - ¿Cuál es la diferencia entre SageMaker y Bedrock?
        - Explícame el modelo de responsabilidad compartida
        - Dame una pregunta de práctica sobre AI Practitioner
        """
    )
    if st.button("🗑️ Limpiar conversación"):
        st.session_state.messages = []
        st.rerun()

# ── Session state ─────────────────────────────────────────────────────────────
if "messages" not in st.session_state:
    st.session_state.messages = []

# ── Header ────────────────────────────────────────────────────────────────────
st.title("Asistente de Certificaciones AWS")
st.caption("Preparación para AI Practitioner · Cloud Practitioner · Generative AI")

# ── Render conversation history ───────────────────────────────────────────────
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# ── Chat input ────────────────────────────────────────────────────────────────
if prompt := st.chat_input("Pregunta sobre AWS, IA generativa o los exámenes de certificación..."):
    # Show user message
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Get and show assistant response
    with st.chat_message("assistant"):
        with st.spinner("Consultando Amazon Bedrock..."):
            try:
                reply = invoke_model(st.session_state.messages)
            except Exception as e:
                reply = f"❌ Error al conectar con Amazon Bedrock: {e}"
        st.markdown(reply)

    st.session_state.messages.append({"role": "assistant", "content": reply})
