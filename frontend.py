import streamlit as st
from ai_researcher_2 import INITIAL_PROMPT, graph, config
from pathlib import Path
import logging
from langchain_core.messages import AIMessage

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Basic app config
st.set_page_config(page_title="Research AI Agent", page_icon="📄")
st.title("📄 Research AI Agent")

# Initialize session state
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []
    logger.info("Initialized chat history")

if "pdf_path" not in st.session_state:
    st.session_state.pdf_path = None

# Chat interface
user_input = st.chat_input("What research topic would you like to explore?")

if user_input:
    # Log and display user input
    logger.info(f"User input: {user_input}")
    st.session_state.chat_history.append(
        {"role": "user", "content": user_input})
    st.chat_message("user").write(user_input)

    # Prepare input for the agent
    chat_input = {"messages": [
        {"role": "system", "content": INITIAL_PROMPT}] + st.session_state.chat_history}
    logger.info("Starting agent processing...")

    # Stream agent response
    full_response = ""
    for s in graph.stream(chat_input, config, stream_mode="values"):
        message = s["messages"][-1]

        # Handle tool calls (log only)
        if getattr(message, "tool_calls", None):
            for tool_call in message.tool_calls:
                logger.info(f"Tool call: {tool_call['name']}")

    # Handle assistant response
        if isinstance(message, AIMessage) and message.content:
            # FIX: Check if content is a list (structured) or string
            if isinstance(message.content, list):
                # Extract only the 'text' parts from the list
                text_content = "".join(
                    [item["text"] for item in message.content if isinstance(
                        item, dict) and "text" in item]
                )
            else:
                text_content = str(message.content)

            # Only write if we actually found text to avoid empty boxes
            if text_content:
                # We use text_content directly because 'values' stream returns the full message at once
                st.chat_message("assistant").write(text_content)

    # Add final response to history
    if full_response:
        st.session_state.chat_history.append(
            {"role": "assistant", "content": full_response})
