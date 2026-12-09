import streamlit as st
from core import Plan, process_message, money

# Page configuration
st.set_page_config(page_title='Savings Goal Planner', page_icon='💰', layout='wide')
st.title('💰 Savings Goal Planner')
st.caption('Conversational savings planning. No bank connections or investment predictions.')

WELCOME_MESSAGE = """
### 👋 Welcome to Savings Goal Planner!

I'm 💰 **your Smart Savings Assistant**, here to help you plan, track, and achieve your financial goals.

🎯 **Let's start your savings journey!**

Please share:

- 💵 **Savings Target:** How much do you want to save?
- 💰 **Current Savings:** How much have you already saved?
- 📅 **Timeline:** In how many months?

💡 **Try saying:**

"My target is ₹1,00,000, I have saved ₹20,000, and I want to achieve it in 8 months."

🔄 *You can update your savings plan anytime!*
"""

# Initialize session state
if "plan" not in st.session_state:
    st.session_state.plan = Plan()

if "history" not in st.session_state:
    st.session_state.history = [{"role": "assistant","content": WELCOME_MESSAGE}]

# Dashboard and Chat Layout
dashboard_col, chat_col = st.columns([3, 2], gap="large")

# ============================================================
# LEFT: SAVINGS DASHBOARD
# ============================================================
# Displays the user's savings plan, including:
#   1. Target savings amount
#   2. Current savings amount
#   3. Remaining savings amount
#   4. Required monthly contribution
#   5. Savings goal completion percentage
#   6. Progress-based motivational messages
# ============================================================
with dashboard_col:

    st.subheader("📊 Savings Dashboard")
    info = st.session_state.plan.summary()
    
    if info:
        col1, col2 = st.columns(2)

        with col1:
            st.metric("🎯 Target Savings",f"₹{info['target']:,.2f}")
            st.metric("💰 Current Savings",f"₹{info['current']:,.2f}")

        with col2:
            st.metric("💵 Remaining Amount",f"₹{info['remaining']:,.2f}")
            st.metric("📅 Monthly Contribution",f"₹{info['monthly']:,.2f}"
            if info["monthly"] is not None
                else "Pending"
            )
        progress = float(info["progress"])  
        st.subheader("🎯 Savings Goal Progress")
        st.progress(min(progress / 100, 1.0),text=f"💰 Goal Completion: {progress:.2f}%")
        
        if progress >= 100:
            st.success("🎉 Congratulations! Your savings goal is achieved!")
        elif progress >= 75:
            st.info("🚀 Almost there! Keep going!")
        elif progress >= 50:
            st.info("👏 Great progress! You're halfway there!")
        else:
            st.info("💪 Keep saving! Every contribution counts.")

    else:
        st.info("Enter your savings details to generate a plan.")


# ============================================================
# RIGHT: SAVINGS ASSISTANT - CONVERSATIONAL INTERFACE
# ============================================================
# Provides an interactive chat interface that allows users to:
#   1. Create a new savings plan using natural-language input.
#   2. Update the savings target, current savings, or timeline.
#   3. View previous user and assistant messages.
#   4. Maintain conversation context across multiple turns.
#   5. Automatically update the savings dashboard after changes.
#
# Chat Layout:
#   - User messages are displayed on the right.
#   - Assistant messages are displayed on the left.
#   - Conversation history is maintained in a scrollable area.
# ============================================================
with chat_col:

    st.subheader("💬 Savings Assistant")

    # Fixed-height scrollable chat history
    with st.container(height=550, border=True):

        for item in st.session_state.history:
            if item["role"] == "user":
                left, right = st.columns([1, 4])
                with right:
                    with st.chat_message("user", avatar="👤"):
                        st.markdown(item["content"])
            else:
                left, right = st.columns([4, 1])
                with left:
                    with st.chat_message("assistant", avatar="💰"):
                        st.markdown(item["content"])

    # Chat input below the scrollable history
    if message := st.chat_input(
       'Example: My target is ₹100000, I have saved ₹20000, in 8 months',
        key="savings_chat"
    ):
        st.session_state.history.append({"role": "user","content": message})
        updated, reply = process_message(st.session_state.plan,message)
        st.session_state.plan = updated
        st.session_state.history.append({"role": "assistant","content": reply})
        st.rerun()
        
# ------------------------------------------------------------
# Compact application disclaimer footer
# ------------------------------------------------------------
st.divider()

st.caption("⚠️ **Disclaimer:** For educational and personal savings planning only. ")
