import streamlit as st
from agent import planner, tools
import datetime

st.set_page_config(page_title="CFO Copilot", layout="wide")
st.title("💼 CFO Copilot")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat messages from history on app rerun
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        if "chart" in message and message["chart"] is not None:
            st.plotly_chart(message["chart"])
        st.write(message["content"])

# React to user input
if question := st.chat_input("Ask a financial question..."):
    # Display user message in chat message container
    st.chat_message("user").write(question)
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": question})

    intent = planner.classify_intent(question)
    answer = "Sorry, I couldn't understand that. Please ask about revenue, opex, gross margin, or cash runway."
    chart = None

    if intent == "revenue_vs_budget":
        month = planner.extract_month(question)
        if month:
            answer, chart = tools.revenue_vs_budget(month)
        else:
            answer = "Please specify a month for the revenue vs. budget analysis (e.g., 'June 2025')."

    elif intent == "gross_margin_trend":
        answer, chart = tools.gross_margin_trend()

    elif intent == "opex_breakdown":
        month = planner.extract_month(question)
        if month:
            answer, chart = tools.opex_breakdown(month)
        else:
            answer = "Please specify a month for the Opex breakdown (e.g., 'June 2025')."

    elif intent == "cash_runway":
        answer, chart = tools.cash_runway()

    elif intent == "ebitda_trend":
        answer, chart = tools.ebitda_trend()

    # Display assistant response in chat message container
    with st.chat_message("assistant"):
        if chart:
            st.plotly_chart(chart)
        st.write(answer)

    # Add assistant response to chat history
    st.session_state.messages.append({"role": "assistant", "content": answer, "chart": chart})
