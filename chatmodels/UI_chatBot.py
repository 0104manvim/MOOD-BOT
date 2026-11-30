import streamlit as st
from dotenv import load_dotenv
from langchain_nvidia_ai_endpoints import ChatNVIDIA
from langchain_core.messages import AIMessage, SystemMessage, HumanMessage

load_dotenv()

st.set_page_config(page_title="Mood Bot", page_icon="🎭", layout="centered")

# ---------- modes (same system prompts as your code) ----------
MODES = {
    1: {
        "name": "Funny",
        "emoji": "😂",
        "tagline": "Jokes, puns and silly vibes",
        "prompt": "you are funny agent, reply with humor and joke",
        "c1": "#f9d423",
        "c2": "#ff4e50",
    },
    2: {
        "name": "Flirty",
        "emoji": "😘",
        "tagline": "Smooth talk and playful charm",
        "prompt": "you are flirty agent, flirt with user",
        "c1": "#ff6a9f",
        "c2": "#c471ed",
    },
    3: {
        "name": "Angry",
        "emoji": "😡",
        "tagline": "Rude replies, zero chill",
        "prompt": "you are angry agent , reply rudely",
        "c1": "#ff512f",
        "c2": "#dd2476",
    },
}




@st.cache_resource
def get_llm():
    api_key = st.secrets.get("NVIDIA_API_KEY")

    if not api_key:
        raise ValueError("NVIDIA_API_KEY is missing in secrets.toml")

    return ChatNVIDIA(
        model="nvidia/nemotron-3.5-super-vl-120b-a12b",
        nvidia_api_key=api_key
    )




llm = get_llm()

# ---------- state ----------
if "mode" not in st.session_state:
    st.session_state.mode = None
if "messages" not in st.session_state:
    st.session_state.messages = []
if "ended" not in st.session_state:
    st.session_state.ended = False


def choose_mode(choice):
    st.session_state.mode = choice
    st.session_state.messages = [SystemMessage(content=MODES[choice]["prompt"])]
    st.session_state.ended = False


def reset():
    st.session_state.mode = None
    st.session_state.messages = []
    st.session_state.ended = False


# ---------- base styling ----------
st.markdown(
    """
    <style>
    #MainMenu, footer {visibility: hidden;}
    .block-container {padding-top: 2rem; max-width: 780px;}
    .hero {text-align: center; margin-bottom: 1.5rem;}
    .hero h1 {font-size: 2.6rem; font-weight: 800; margin-bottom: .2rem;}
    .hero p {opacity: .7; font-size: 1.05rem;}
    .mode-card {
        border-radius: 20px; padding: 1.4rem .8rem; text-align: center;
        color: white; box-shadow: 0 8px 24px rgba(0,0,0,.18);
        transition: transform .2s ease;
    }
    .mode-card:hover {transform: translateY(-4px);}
    .mode-card .emoji {font-size: 2.8rem;}
    .mode-card .title {font-size: 1.3rem; font-weight: 700; margin-top: .3rem;}
    .mode-card .tag {font-size: .85rem; opacity: .9; margin-top: .2rem;}
    div.stButton > button {
        width: 100%; border-radius: 12px; font-weight: 600;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ---------- screen 1: choose mode ----------
if st.session_state.mode is None:
    st.markdown(
        """
        <div class="hero">
            <h1>🎭 Mood Bot</h1>
            <p>Choose your AI mode to start chatting</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    cols = st.columns(3)
    for col, (key, m) in zip(cols, MODES.items()):
        with col:
            st.markdown(
                f"""
                <div class="mode-card" style="background: linear-gradient(135deg, {m['c1']}, {m['c2']});">
                    <div class="emoji">{m['emoji']}</div>
                    <div class="title">{m['name']}</div>
                    <div class="tag">{m['tagline']}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )
            st.button(
                f"Start {m['name']}",
                key=f"mode_{key}",
                on_click=choose_mode,
                args=(key,),
            )

# ---------- screen 2: chat ----------
else:
    m = MODES[st.session_state.mode]
    messages = st.session_state.messages

    st.markdown(
        f"""
        <style>
        .chat-header {{
            background: linear-gradient(135deg, {m['c1']}, {m['c2']});
            color: white; border-radius: 20px; padding: 1.1rem 1.4rem;
            display: flex; align-items: center; gap: .9rem;
            box-shadow: 0 8px 24px rgba(0,0,0,.18); margin-bottom: 1.2rem;
        }}
        .chat-header .big {{font-size: 2.2rem;}}
        .chat-header .t {{font-size: 1.3rem; font-weight: 700; line-height: 1.2;}}
        .chat-header .s {{font-size: .85rem; opacity: .9;}}
        [data-testid="stChatMessage"] {{
            border-radius: 16px; padding: .8rem 1rem; margin-bottom: .5rem;
            background: rgba(128,128,128,.08);
        }}
        [data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]) {{
            background: linear-gradient(135deg, {m['c1']}33, {m['c2']}33);
        }}
        </style>
        <div class="chat-header">
            <div class="big">{m['emoji']}</div>
            <div>
                <div class="t">{m['name']} Mode</div>
                <div class="s">{m['tagline']}</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    with st.sidebar:
        st.markdown("### 🎭 Mood Bot")
        st.write(f"Current mode: **{m['emoji']} {m['name']}**")
        st.button("🔄 Change mode", on_click=reset)

    # history (system message stays hidden)
    for msg in messages:
        if isinstance(msg, HumanMessage):
            with st.chat_message("user", avatar="🧑"):
                st.write(msg.content)
        elif isinstance(msg, AIMessage):
            with st.chat_message("assistant", avatar=m["emoji"]):
                st.write(msg.content)

    if len(messages) == 1:
        st.caption("Say something to start. Type 0 to end the chat.")

    if st.session_state.ended:
        st.info("Chat ended.")
        st.button("Start new chat", on_click=reset)
    else:
        prompt = st.chat_input("You : ")

        if prompt:
            messages.append(HumanMessage(content=prompt))
            with st.chat_message("user", avatar="🧑"):
                st.write(prompt)

            # "0" ends the chat, same as the original loop
            if prompt == "0":
                st.session_state.ended = True
                st.rerun()
            else:
                with st.chat_message("assistant", avatar=m["emoji"]):
                    with st.spinner(f"{m['name']} bot is typing..."):
                       try:
                            response = llm.invoke(messages)

                       except Exception as e:
                                st.error("NVIDIA API Error")
                                st.code(str(e))
                                st.stop()
                    st.write(response.content)
                messages.append(AIMessage(content=response.content))