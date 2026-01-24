import streamlit as st
from openai import OpenAI
import json
from datetime import datetime

# Page configuration
st.set_page_config(page_title="AI Chatbot", page_icon="💬", layout="wide")

# Show title and description
st.title("💬 AI Chatbot")
st.write(
    "An enhanced chatbot powered by OpenAI's GPT models with customizable settings. "
    "To use this app, you need to provide an OpenAI API key, which you can get [here](https://platform.openai.com/account/api-keys)."
)

# Sidebar for settings
with st.sidebar:
    st.header("⚙️ Settings")
    
    # API Key input
    openai_api_key = st.text_input("OpenAI API Key", type="password", key="api_key")
    
    if openai_api_key:
        st.success("API Key provided ✓")
        
        # Model selection
        st.subheader("Model Configuration")
        model_choice = st.selectbox(
            "Select Model",
            ["gpt-3.5-turbo", "gpt-4", "gpt-4-turbo", "gpt-4o", "gpt-4o-mini"],
            index=0,
            help="Choose the OpenAI model to use"
        )
        
        # Temperature slider
        temperature = st.slider(
            "Temperature",
            min_value=0.0,
            max_value=2.0,
            value=0.7,
            step=0.1,
            help="Controls randomness. Lower = more focused, Higher = more creative"
        )
        
        # Max tokens
        max_tokens = st.number_input(
            "Max Tokens",
            min_value=100,
            max_value=4000,
            value=1000,
            step=100,
            help="Maximum length of the response"
        )
        
        # System prompt
        st.subheader("System Prompt")
        system_prompt = st.text_area(
            "Customize chatbot behavior",
            value="You are a helpful assistant.",
            height=100,
            help="Define the chatbot's personality and behavior"
        )
        
        # Chat controls
        st.subheader("Chat Controls")
        col1, col2 = st.columns(2)
        
        with col1:
            if st.button("🗑️ Clear Chat", use_container_width=True):
                st.session_state.messages = []
                st.rerun()
        
        with col2:
            if st.button("💾 Export Chat", use_container_width=True):
                if "messages" in st.session_state and st.session_state.messages:
                    chat_export = {
                        "timestamp": datetime.now().isoformat(),
                        "model": model_choice,
                        "messages": st.session_state.messages
                    }
                    st.download_button(
                        label="Download JSON",
                        data=json.dumps(chat_export, indent=2),
                        file_name=f"chat_history_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json",
                        mime="application/json",
                        use_container_width=True
                    )
                else:
                    st.warning("No messages to export")
        
        # Statistics
        if "messages" in st.session_state:
            st.subheader("📊 Statistics")
            user_msgs = len([m for m in st.session_state.messages if m["role"] == "user"])
            assistant_msgs = len([m for m in st.session_state.messages if m["role"] == "assistant"])
            st.metric("Total Messages", len(st.session_state.messages))
            st.metric("User Messages", user_msgs)
            st.metric("Assistant Messages", assistant_msgs)

# Main chat interface
if not openai_api_key:
    st.info("👈 Please add your OpenAI API key in the sidebar to continue.", icon="🗝️")
else:
    try:
        # Create an OpenAI client
        client = OpenAI(api_key=openai_api_key)

        # Initialize session state for messages
        if "messages" not in st.session_state:
            st.session_state.messages = []

        # Display existing chat messages
        for message in st.session_state.messages:
            with st.chat_message(message["role"]):
                st.markdown(message["content"])

        # Chat input
        if prompt := st.chat_input("What would you like to know?"):
            # Store and display user message
            st.session_state.messages.append({"role": "user", "content": prompt})
            with st.chat_message("user"):
                st.markdown(prompt)

            # Prepare messages with system prompt
            messages_with_system = [{"role": "system", "content": system_prompt}]
            messages_with_system.extend([
                {"role": m["role"], "content": m["content"]}
                for m in st.session_state.messages
            ])

            # Generate response
            try:
                with st.chat_message("assistant"):
                    stream = client.chat.completions.create(
                        model=model_choice,
                        messages=messages_with_system,
                        temperature=temperature,
                        max_tokens=max_tokens,
                        stream=True,
                    )
                    response = st.write_stream(stream)
                
                st.session_state.messages.append({"role": "assistant", "content": response})
                
            except Exception as e:
                st.error(f"Error generating response: {str(e)}")
                if "invalid_api_key" in str(e).lower() or "incorrect api key" in str(e).lower():
                    st.error("Invalid API key. Please check your OpenAI API key.")
                elif "quota" in str(e).lower():
                    st.error("API quota exceeded. Please check your OpenAI account.")
                elif "model" in str(e).lower():
                    st.error(f"Model '{model_choice}' may not be available with your API key. Try 'gpt-3.5-turbo'.")
                    
    except Exception as e:
        st.error(f"Error initializing OpenAI client: {str(e)}")
        st.info("Please verify your API key is correct.")
