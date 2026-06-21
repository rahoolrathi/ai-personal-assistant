import streamlit as st
import requests

# create the title for the page
st.title("🤝 Your Personal Assistant")

# add subheader
st.subheader("What can your personal assistant do?")

# create a list of what your assistant can do
st.markdown("""
            1. Answer questions on various topics.   
            2. Arrange Calendar events and meetings.  
            3. Read your emails and send replies, can even summarize them for you.
            4. Manage your tasks and to-do lists.
            5. Take quick notes for you.
            6. Track your expenses and budgeting.
            """)

# add chats subheader
st.subheader("💬 Chat with your assistant")

# create a session state for message history
if "messages" not in st.session_state:
    st.session_state.messages = []

# show the messages in chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# create a chat input box
user_message = st.chat_input("Ask me anything...")

# if user sends a message
if user_message:
    with st.chat_message("user"):
        st.markdown(user_message)
        st.session_state.messages.append({"role": "user", "content": user_message})

    # show a spinner while waiting for AI response
    with st.spinner("Thinking..."):
        try:
            response = requests.post(
                "https://rahool98.app.n8n.cloud/webhook/32329854-0589-4836-b135-0f593a18b3bd",
                json={"message": user_message},
                timeout=60
            )
            response.raise_for_status()
            data = response.json()

            # handle different response structures from n8n
            if isinstance(data, list):
                ai_response = data[0].get("output") or data[0].get("text") or str(data[0])
            elif isinstance(data, dict):
                ai_response = data.get("output") or data.get("text") or data.get("message") or str(data)
            else:
                ai_response = str(data)

        except requests.exceptions.Timeout:
            ai_response = "⏳ The assistant is taking too long to respond. Please try again."
        except requests.exceptions.ConnectionError:
            ai_response = " Cannot connect to n8n. Make sure your workflow is Active."
        except Exception as e:
            ai_response = f" Error: {str(e)}"

    # display the AI response in chat
    with st.chat_message("assistant"):
        st.markdown(ai_response)
        st.session_state.messages.append({"role": "assistant", "content": ai_response})