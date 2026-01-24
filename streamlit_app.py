import streamlit as st
import requests
import json

# Show title and description.
st.title("💬 Chatbot")
st.write(
    "This is a simple chatbot that uses X.AI's Grok model via Blackbox AI (free tier). "
    "To use this app, you need to provide a Blackbox AI API key, which you can get [here](https://www.blackbox.ai/). "
    "This chatbot uses the blackboxai/x-ai/grok-code-fast-1:free model."
)

# Ask user for their Blackbox AI API key via `st.text_input`.
# Alternatively, you can store the API key in `./.streamlit/secrets.toml` and access it
# via `st.secrets`, see https://docs.streamlit.io/develop/concepts/connections/secrets-management
blackbox_api_key = st.text_input("Blackbox AI API Key", type="password")
if not blackbox_api_key:
    st.info("Please add your Blackbox AI API key to continue.", icon="🗝️")
else:

    # Create a session state variable to store the chat messages. This ensures that the
    # messages persist across reruns.
    if "messages" not in st.session_state:
        st.session_state.messages = []

    # Display the existing chat messages via `st.chat_message`.
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # Create a chat input field to allow the user to enter a message. This will display
    # automatically at the bottom of the page.
    if prompt := st.chat_input("What is up?"):

        # Store and display the current prompt.
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        # Generate a response using the Blackbox AI API.
        with st.chat_message("assistant"):
            message_placeholder = st.empty()
            full_response = ""
            
            try:
                # Prepare the API request
                headers = {
                    "Authorization": f"Bearer {blackbox_api_key}",
                    "Content-Type": "application/json"
                }
                
                payload = {
                    "model": "blackboxai/x-ai/grok-code-fast-1:free",
                    "messages": [
                        {"role": m["role"], "content": m["content"]}
                        for m in st.session_state.messages
                    ],
                    "stream": False
                }
                
                # Make the API request
                response = requests.post(
                    "https://api.blackbox.ai/v1/chat/completions",
                    headers=headers,
                    json=payload,
                    timeout=30
                )
                
                if response.status_code == 200:
                    result = response.json()
                    full_response = result.get("choices", [{}])[0].get("message", {}).get("content", "No response generated.")
                    message_placeholder.markdown(full_response)
                else:
                    full_response = f"Error: API returned status code {response.status_code}. {response.text}"
                    message_placeholder.markdown(full_response)
                    
            except Exception as e:
                full_response = f"Error: {str(e)}"
                message_placeholder.markdown(full_response)
        
        st.session_state.messages.append({"role": "assistant", "content": full_response})
