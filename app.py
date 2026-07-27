import streamlit as st
import pandas as pd
import os
from dotenv import load_dotenv
from monday_client import MondayClient
from data_cleaner import DataResilienceEngine
from agent import MondayBIAgent

# Load environment variables from .env
load_dotenv()

st.set_page_config(page_title="Skylark Drones - BI Agent", page_icon="🛸", layout="wide")

st.title("🛸 Skylark Drones - Founder BI Agent")
st.caption("Powered by Monday.com API & Groq Agent Engine")

# Sidebar - Configuration
with st.sidebar:
    st.header("🔑 Credentials & Setup")
    monday_api_key = st.text_input("Monday.com API Token", type="password", value=os.getenv("MONDAY_API_KEY", ""))
    groq_api_key = st.text_input("Groq API Key", type="password", value=os.getenv("GROQ_API_KEY", ""))
    
    st.divider()
    st.header("📋 Board Configuration")
    deals_board_id = st.text_input("Deals Board ID", value="5030221984")
    work_orders_board_id = st.text_input("Work Orders Board ID", value="5030221757")
    
    fetch_btn = st.button("🔄 Sync Monday.com Data")

# Session State Initialization
if "messages" not in st.session_state:
    st.session_state.messages = []
if "deals_df" not in st.session_state:
    st.session_state.deals_df = pd.DataFrame()
if "work_orders_df" not in st.session_state:
    st.session_state.work_orders_df = pd.DataFrame()
if "caveats" not in st.session_state:
    st.session_state.caveats = []

# Data Syncing Logic
if fetch_btn:
    if not monday_api_key:
        st.error("Please enter a valid Monday.com API Token.")
    else:
        with st.spinner("Fetching and normalizing board data..."):
            try:
                client = MondayClient(api_key=monday_api_key)
                
                raw_deals = client.fetch_board_data(deals_board_id) if deals_board_id else pd.DataFrame()
                raw_wo = client.fetch_board_data(work_orders_board_id) if work_orders_board_id else pd.DataFrame()
                
                clean_deals, deals_caveats = DataResilienceEngine.clean_deals_data(raw_deals)
                clean_wo, wo_caveats = DataResilienceEngine.clean_work_orders_data(raw_wo)
                
                st.session_state.deals_df = clean_deals
                st.session_state.work_orders_df = clean_wo
                st.session_state.caveats = deals_caveats + wo_caveats
                
                st.success("Board data synced successfully!")
            except Exception as e:
                st.error(f"Error fetching data: {str(e)}")

# Tabs UI
tab_chat, tab_leadership, tab_data = st.tabs(["💬 Conversational BI Agent", "📊 Leadership Update Brief", "🔎 Data Health & Quality"])

with tab_chat:
    st.subheader("Ask Executive & Operational Questions")
    
    # Quick suggestion chips
    cols = st.columns(3)
    if cols[0].button("📈 Pipeline for Energy sector this quarter?"):
        st.session_state.prompt_input = "How's our pipeline looking for the energy sector this quarter?"
    if cols[1].button("⚠️ Operational bottlenecks in active Work Orders?"):
        st.session_state.prompt_input = "What are the major operational bottlenecks in our active work orders?"
    if cols[2].button("💰 Total Revenue vs Target?"):
        st.session_state.prompt_input = "Summarize total deals revenue vs active operational work orders."

    # Render Chat History
    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    # Handle Input
    user_input = st.chat_input("Ask a question about sales pipeline, work orders, or sector performance...")
    if hasattr(st.session_state, "prompt_input") and st.session_state.prompt_input:
        user_input = st.session_state.prompt_input
        st.session_state.prompt_input = None

    if user_input:
        st.session_state.messages.append({"role": "user", "content": user_input})
        with st.chat_message("user"):
            st.markdown(user_input)

        if not groq_api_key:
            st.warning("Please enter your Groq API key in the sidebar to generate answers.")
        else:
            with st.chat_message("assistant"):
                with st.spinner("Analyzing across boards..."):
                    try:
                        agent = MondayBIAgent(groq_api_key=groq_api_key)
                        answer = agent.answer_query(
                            user_query=user_input,
                            deals_df=st.session_state.deals_df,
                            work_orders_df=st.session_state.work_orders_df,
                            caveats=st.session_state.caveats
                        )
                        st.markdown(answer)
                        st.session_state.messages.append({"role": "assistant", "content": answer})
                    except Exception as e:
                        st.error(f"Error processing query: {str(e)}")

with tab_leadership:
    st.subheader("📋 Founder Leadership Briefing")
    if st.button("⚡ Generate Leadership Update Memo"):
        if not groq_api_key:
            st.error("Groq API key required.")
        else:
            with st.spinner("Synthesizing leadership briefing..."):
                try:
                    agent = MondayBIAgent(groq_api_key=groq_api_key)
                    brief = agent.generate_leadership_update(
                        st.session_state.deals_df,
                        st.session_state.work_orders_df,
                        st.session_state.caveats
                    )
                    st.markdown(brief)
                except Exception as e:
                    st.error(f"Error generating brief: {str(e)}")

with tab_data:
    st.subheader("Data Quality & Resilience Report")
    st.markdown("### Identified Data Caveats")
    if st.session_state.caveats:
        for c in st.session_state.caveats:
            st.warning(f"• {c}")
    else:
        st.info("No data quality warnings or sync completed.")
        
    c1, c2 = st.columns(2)
    with c1:
        st.markdown("#### Cleaned Deals Board Data")
        st.dataframe(st.session_state.deals_df, use_container_width=True)
    with c2:
        st.markdown("#### Cleaned Work Orders Data")
        st.dataframe(st.session_state.work_orders_df, use_container_width=True)