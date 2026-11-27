# aureum_app.py

import streamlit as st
import pandas as pd
import os
from dotenv import load_dotenv
from groq import Groq
import logging

# Setup
logging.basicConfig(level=logging.INFO)
load_dotenv()
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
client = Groq(api_key=GROQ_API_KEY)

# Core LLM Handler

def call_aureum(prompt: str, model="llama-3.3-70b-versatile") -> str:
    try:
        response = client.chat.completions.create(
            model=model,
            messages=[
                {"role": "system", "content": "You are AUREUM, the global AI general partner and compliance oracle for sovereign funds and institutional capital."},
                {"role": "user", "content": prompt}
            ]
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        return f"Error: {e}"

# Agent Modules

def legal_ops_agent(context: str, doc_type: str):
    prompt = f"Generate a {doc_type} document for a global fund based on this context: {context}"
    return call_aureum(prompt)

def jurisdictional_mapping_agent(context: str):
    prompt = f"Map this fund structure across global jurisdictions and highlight compliance flags: {context}"
    return call_aureum(prompt)

def esg_lp_agent(lp_profile: str):
    prompt = f"Based on this LP ESG profile, generate a custom scoring rubric and roadmap: {lp_profile}"
    return call_aureum(prompt)

def governance_sim_agent(board_context: str):
    prompt = f"Simulate a fund board decision or DAO governance vote: {board_context}"
    return call_aureum(prompt)

def capital_dna_agent(fund_profile: str):
    prompt = f"Extract the regulatory and strategic DNA of this fund: {fund_profile}"
    return call_aureum(prompt)

# UI

def main():
    st.set_page_config("AUREUM – Global Institutional AI", page_icon="🧬", layout="wide")
    st.title("🧬 AUREUM – Autonomous Global Asset Sovereignty Engine")
    st.markdown("AUREUM is your AI General Partner, Legal Strategist, ESG Oracle, and Compliance Architect in one platform.")

    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "📄 Legal Ops",
        "🌍 Jurisdiction Mapping",
        "🌱 ESG for LPs",
        "🗳 Governance Sim",
        "🧬 Capital DNA"
    ])

    with tab1:
        st.subheader("📄 Institutional Legal Documents")
        doc_type = st.selectbox("Document Type", ["LPA", "NDA", "Side Letter", "Resolution"])
        context = st.text_area("Legal Context")
        if st.button("Generate Document"):
            st.text_area("Document Output", legal_ops_agent(context, doc_type), height=400)

    with tab2:
        st.subheader("🌍 Global Jurisdiction Compliance")
        context = st.text_area("Describe fund or asset structure")
        if st.button("Map Jurisdictions"):
            st.text_area("Mapping Result", jurisdictional_mapping_agent(context), height=400)

    with tab3:
        st.subheader("🌱 ESG Scoring for LP")
        lp_profile = st.text_area("Describe LP ESG profile or concerns")
        if st.button("Generate ESG Report"):
            st.text_area("ESG Roadmap", esg_lp_agent(lp_profile), height=400)

    with tab4:
        st.subheader("🗳 Governance Simulation")
        board_context = st.text_area("Describe board or DAO scenario")
        if st.button("Simulate Vote"):
            st.text_area("Outcome", governance_sim_agent(board_context), height=400)

    with tab5:
        st.subheader("🧬 Fund Capital DNA")
        fund_profile = st.text_area("Describe fund mission, investor mix, risk policy")
        if st.button("Analyze Capital DNA"):
            st.text_area("AI Profile Output", capital_dna_agent(fund_profile), height=400)

if __name__ == "__main__":
    main()
