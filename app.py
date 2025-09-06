import streamlit as st
import random
import json

# Load Lottie animation
def load_lottie(filepath):
    try:
        with open(filepath, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        st.warning("🎥 Animation file not found. Add celebration.json to the assets folder.")
        return None

# Initialize game state
def init_game():
    if "difficulty" not in st.session_state:
        st.session_state.difficulty = "Medium"
    if "number" not in st.session_state:
        set_difficulty(st.session_state.difficulty)
    if "attempts" not in st.session_state:
        st.session_state.attempts = 0
    if "score" not in st.session_state:
        st.session_state.score = {"wins": 0, "losses": 0, "streak": 0}
    if "game_over" not in st.session_state:
        st.session_state.game_over = False
    if "feedback" not in st.session_state:
        st.session_state.feedback = ""

# Set difficulty and generate number
def set_difficulty(level):
    ranges = {"Easy": 10, "Medium": 50, "Hard": 100}
    st.session_state.difficulty = level
    st.session_state.number = random.randint(1, ranges[level])
    st.session_state.attempts = 0
    st.session_state.game_over = False
    st.session_state.feedback = ""

# Check user's guess
def check_guess(guess):
    st.session_state.attempts += 1
    target = st.session_state.number
    if guess < target:
        st.session_state.feedback = "🔻 Too low!"
    elif guess > target:
        st.session_state.feedback = "🔺 Too high!"
    else:
        st.session_state.feedback = f"🎉 Correct! You guessed it in {st.session_state.attempts} attempts."
        st.session_state.score["wins"] += 1
        st.session_state.score["streak"] += 1
        st.session_state.game_over = True

# Give up logic
def give_up():
    st.session_state.score["losses"] += 1
    st.session_state.score["streak"] = 0
    st.session_state.feedback = f"❌ You gave up! The number was {st.session_state.number}."
    st.session_state.game_over = True

# Reset game
def reset_game():
    set_difficulty(st.session_state.difficulty)

# Setup
init_game()
st.set_page_config(page_title="Guessing Game", page_icon="🎯", layout="centered")
st.title("🎯 Number Guessing Game")
st.markdown("Welcome, Vani! Choose your difficulty and try to guess the number!")

# Sidebar
st.sidebar.header("🎮 Game Settings")
difficulty = st.sidebar.radio("Select Difficulty", ["Easy", "Medium", "Hard"], index=["Easy", "Medium", "Hard"].index(st.session_state.difficulty))
if difficulty != st.session_state.difficulty:
    set_difficulty(difficulty)

st.sidebar.markdown("---")
st.sidebar.subheader("📊 Your Score")
st.sidebar.write(f"🏆 Wins: {st.session_state.score['wins']}")
st.sidebar.write(f"💔 Losses: {st.session_state.score['losses']}")
st.sidebar.write(f"🔥 Streak: {st.session_state.score['streak']}")

# Main game interface
max_val = {"Easy": 10, "Medium": 50, "Hard": 100}[st.session_state.difficulty]
if not st.session_state.game_over:
    guess = st.number_input(f"Enter your guess (1–{max_val}):", min_value=1, max_value=max_val, step=1)
    col1, col2 = st.columns([2, 1])
    with col1:
        if st.button("Submit Guess"):
            check_guess(guess)
            st.markdown(f"**{st.session_state.feedback}**")
    with col2:
        if st.button("Give Up 😞"):
            give_up()
            st.markdown(f"**{st.session_state.feedback}**")
else:
    st.success(st.session_state.feedback)
    animation = load_lottie("assets/celebration.json")
    if animation and "Correct!" in st.session_state.feedback:
        st.markdown("### 🎊 You nailed it!")
        st.lottie(animation, height=200)
    if st.button("Play Again"):
        reset_game()

# Footer
st.markdown("---")
st.caption("Built with ❤️ using Streamlit and Lottie animations.")