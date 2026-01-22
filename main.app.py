import streamlit as st
import time

# Page config
st.set_page_config(
    page_title="Friend Chat Bot",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- Custom CSS for Premium Look ---
st.markdown("""
<style>
    /* Import Google Font */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600&display=swap');

    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }

    /* Main Chat Container */
    .stApp {
        background: linear-gradient(135deg, #2b2d42 0%, #1a1a2e 100%);
        color: #edf2f4; /* General text color: Off-white */
    }

    /* Chat Bubbles */
    .stChatMessage {
        background-color: rgba(255, 255, 255, 0.08);
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 20px;
        padding: 15px;
        margin-bottom: 10px;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        transition: transform 0.2s;
    }
    
    /* Target Markdown text inside chat for specific colors */
    .stChatMessage p {
        color: #e0e0e0; /* Default chat text */
        font-size: 1.05rem;
    }

    .stChatMessage:hover {
        transform: translateY(-2px);
        background-color: rgba(255, 255, 255, 0.12);
    }

    /* Avatar Styling */
    .stChatMessage .stChatMessageAvatar {
        background-color: #ef233c; /* Reddish avatar for contrast */
        color: white;
    }

    /* Input Styling */
    .stChatInput textarea {
        background-color: #2b2d42 !important;
        color: #8d99ae !important; /* Placeholder/Text color */
        border: 1px solid #8d99ae !important;
        border-radius: 25px !important;
    }
    
    /* Header Styling */
    h1 {
        color: #8d99ae !important; /* Cool greyish blue */
        text-shadow: 0 2px 4px rgba(0,0,0,0.5);
        font-weight: 700 !important;
    }

    /* Sidebar */
    [data-testid="stSidebar"] {
        background-color: #1a1a2e;
        border-right: 1px solid rgba(255,255,255,0.05);
    }
    
    /* Custom classes for User vs Bot (Streamlit doesn't inject these automatically into the div, but we can try generic selectors if needed or just rely on the bubble) */
</style>
""", unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/4712/4712035.png", width=100)
    st.title("Settings")
    st.markdown("---")
    if st.button("🔄 Restart Conversation", use_container_width=True):
        for key in st.session_state.keys():
            del st.session_state[key]
        st.rerun()
    st.markdown("### About")
    st.info("Ye ek interactive Hindi Chatt App hai jo Taiyab Boss ke doston ke liye banaya gaya hai.")

st.title("🤖 Chat Bot Pro")
st.caption("AI-Powered Interactive Assistant (Hindi Version)")
st.markdown("---")

# Initialize session state variables
if "messages" not in st.session_state:
    st.session_state.messages = []
if "step" not in st.session_state:
    st.session_state.step = 0  # 0: Ask Name, 1: Ask Friend, 2: Branch logic
if "user_name" not in st.session_state:
    st.session_state.user_name = ""

# Function to add message to chat history
def add_message(role, content):
    st.session_state.messages.append({"role": role, "content": content})

# Simulate typing effect
def bot_speak(content):
    with st.chat_message("assistant", avatar="🤖"):
        message_placeholder = st.empty()
        full_response = ""
        # Simulate typing
        for chunk in content.split():
            full_response += chunk + " "
            time.sleep(0.05) # Adjust speed
            message_placeholder.markdown(full_response + "▌")
        message_placeholder.markdown(full_response)
    add_message("assistant", content)

# Display chat messages from history on app rerun
for message in st.session_state.messages:
    avatar = "🤖" if message["role"] == "assistant" else "👤"
    with st.chat_message(message["role"], avatar=avatar):
        st.write(message["content"])

# --- Logic Flow ---

# Step 0: Initial Greeting
if not st.session_state.messages and st.session_state.step == 0:
    bot_speak("Namaste! Aapka naam kya hai? (Enter your name)")

# Processing User Input
if prompt := st.chat_input("Yahan likhein..."):
    # 1. Display user message
    add_message("user", prompt)
    with st.chat_message("user", avatar="👤"):
        st.write(prompt)

    # 2. bot logic based on step (Wait a bit for realism)
    time.sleep(0.5) 

    if st.session_state.step == 0:
        st.session_state.user_name = prompt
        bot_speak(f"Ok sir, **{prompt}** ji.")
        time.sleep(0.5)
        bot_speak("Kya aap **Taiyab boss** ke dost ho? (Likhein 'ha' ya 'nahi')")
        st.session_state.step = 1

    elif st.session_state.step == 1:
        answer = prompt.lower().strip()
        st.session_state.friend_status = answer 
        bot_speak(f"Aap kya '{prompt}' kehna chahte ho?")
        st.session_state.step = 2
        
    elif st.session_state.step == 2:
        bot_speak("Ye to sahi hi hai.")
        
        # Branching logic
        is_friend = any(x in st.session_state.friend_status for x in ["ha", "haan", "yes", "y", "tru", "sahi"])
        
        time.sleep(0.5)
        if is_friend:
            st.session_state.step = 3 # Branch A
            bot_speak("Wha! **Boss ke dost** ka swagat hai! 🎉")
            time.sleep(0.5)
            bot_speak("Sir aap kya kehna chahte hain?")
        else:
            st.session_state.step = 4 # Branch B
            bot_speak("Achha, koi nhi.")
            time.sleep(0.5)
            bot_speak("Aapko kis se milna hai?")

    elif st.session_state.step == 3:
        bot_speak(f"Sahi baat hai, {prompt}.")
        time.sleep(0.5)
        bot_speak("✅ Chat finished. Thank you!")
        st.session_state.step = 99

    elif st.session_state.step == 4:
        bot_speak("Theek hai, ye to sahi hai.")
        time.sleep(0.5)
        bot_speak("✅ Chat finished. Thank you!")
        st.session_state.step = 99

    elif st.session_state.step == 99:
         bot_speak("Conversation poori ho chuki hai. Restart karne ke liye Sidebar me 'Restart' dabayein.")
