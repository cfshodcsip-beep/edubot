import streamlit as st

st.set_page_config(
    page_title="EduBot - Learning Assistant",
    page_icon="🤖",
    layout="centered"
)

def chatbot_response(user_input):
    message = user_input.lower().strip()

    if any(word in message for word in ["hello", "hi", "hey"]):
        return "Hello! 👋 Welcome to EduBot. How can I help you?"
    elif "your name" in message:
        return "I am EduBot, your educational assistant!"
    elif "python" in message:
        return "Python is a high-level programming language used in AI, web development and data science."
    elif "variable" in message:
        return "A variable is a named reference used to store data. Example: x = 10"
    elif "list" in message:
        return "A Python list is an ordered and mutable collection. Example: fruits = ['Apple', 'Mango']"
    elif "tuple" in message:
        return "A tuple is an ordered and immutable collection. Example: numbers = (10, 20, 30)"
    elif "loop" in message:
        return "Loops repeat instructions. Python has for loops and while loops."
    elif "function" in message:
        return "A function is a reusable block of code. In Python, define it using the def keyword."
    elif "computer" in message:
        return "A computer is an electronic device that accepts input, processes data and produces output."
    elif "sql" in message or "database" in message:
        return "SQL stands for Structured Query Language. It is used to manage and retrieve database records."
    elif "thank" in message:
        return "You're welcome! Happy learning! 😊"
    elif "bye" in message:
        return "Goodbye! Keep learning and keep growing! 🌟"
    else:
        return (
            "Sorry, I don't know the answer yet. Try asking about Python, "
            "variables, lists, tuples, loops, functions, computers or SQL."
        )

st.sidebar.title("🤖 EduBot")
st.sidebar.write("Your Learning Assistant")
st.sidebar.info("Ask questions about Python and Computer Science.")
st.sidebar.caption("A beginner-friendly rule-based chatbot.")

if "messages" not in st.session_state:
    st.session_state.messages = []

if st.sidebar.button("Clear Chat"):
    st.session_state.messages = []
    st.rerun()

st.title("🤖 EduBot – Your Learning Assistant")
st.write("Hello, student! Ask me a Computer Science question.")

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

user_input = st.chat_input("Type your question here...")

if user_input:
    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )
    response = chatbot_response(user_input)
    st.session_state.messages.append(
        {"role": "assistant", "content": response}
    )
    st.rerun()

st.divider()
st.caption("EduBot | Mini Project using Python and Streamlit")
