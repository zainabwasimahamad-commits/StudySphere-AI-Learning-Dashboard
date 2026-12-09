import os
import base64
import hashlib
import streamlit as st

from modules.pdf_reader import extract_pages
from modules.ai_helper import generate_summary
from modules.flashcards import generate_flashcards
from modules.quiz import generate_quiz
from modules.qa import ask_question_rag
from modules.vector_store import build_index, search_index
from modules.auth import create_database, register_user, login_user
st.set_page_config(
    page_title="StudySphere AI",
    page_icon="📚",
    layout="wide"
)


# =====================================================
# PAGE SETTINGS
# =====================================================
st.set_page_config(
    page_title="STUDYSPHERE AI",
    page_icon="🎓",
    layout="wide"
)


# =====================================================
# BACKGROUND IMAGE
# =====================================================
def set_background(image_file):

    if not os.path.exists(image_file):
        return

    with open(image_file, "rb") as image:
        encoded = base64.b64encode(image.read()).decode()

    st.markdown(
        f"""
        <style>
        .stApp {{
            background-image:
                linear-gradient(
                    rgba(10, 5, 25, 0.72),
                    rgba(10, 5, 25, 0.82)
                ),
                url("data:image/png;base64,{encoded}");

            background-size: cover;
            background-position: center;
            background-attachment: fixed;
        }}
        </style>
        """,
        unsafe_allow_html=True
    )


set_background("background.png")


# =====================================================
# COMPLETE DESIGN AND TEXT VISIBILITY FIX
# =====================================================
st.markdown("""
<style>

/* MAIN APP */
.stApp {
    background-color: transparent !important;
    color: #ffffff !important;
    color-scheme: dark;
}

/* MAIN CONTENT */
[data-testid="stAppViewContainer"],
[data-testid="stMain"],
[data-testid="stMainBlockContainer"] {
    background-color: transparent !important;
}

/* MAIN TEXT */
h1, h2, h3, h4, h5, h6,
p, li, label,
.stMarkdown,
[data-testid="stMarkdownContainer"],
[data-testid="stWidgetLabel"] p {
    color: #ffffff !important;
}

/* SIDEBAR */
[data-testid="stSidebar"] {
    background-color: #17112d !important;
}

[data-testid="stSidebar"] * {
    color: #ffffff !important;
}

/* TEXT INPUT */
.stTextInput input,
.stTextArea textarea,
[data-baseweb="input"] input {
    background-color: #241b40 !important;
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
    border: 1px solid #9b6dff !important;
    border-radius: 8px !important;
}

/* INPUT PLACEHOLDER */
input::placeholder,
textarea::placeholder {
    color: #c4b5fd !important;
    -webkit-text-fill-color: #c4b5fd !important;
}

/* PASSWORD */
input[type="password"] {
    background-color: #241b40 !important;
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
}

/* BUTTONS */
.stButton button,
.stFormSubmitButton button {
    background: linear-gradient(
        90deg,
        #7c3aed,
        #9333ea
    ) !important;

    color: #ffffff !important;
    border: none !important;
    border-radius: 10px !important;
    font-weight: bold !important;
}

.stButton button *,
.stFormSubmitButton button * {
    color: #ffffff !important;
}

.stButton button:hover,
.stFormSubmitButton button:hover {
    background: #6d28d9 !important;
}

/* TABS */
[data-baseweb="tab-list"] {
    background-color: #241b40 !important;
    border-radius: 10px !important;
}

[data-baseweb="tab"] {
    background-color: #241b40 !important;
    color: #ffffff !important;
}

[data-baseweb="tab"] * {
    color: #ffffff !important;
}

/* FORMS */
[data-testid="stForm"] {
    background-color: rgba(36, 27, 64, 0.97) !important;
    border: 1px solid #8b5cf6 !important;
    border-radius: 12px !important;
    padding: 20px !important;
}

[data-testid="stForm"] * {
    color: #ffffff !important;
}

/* CONTAINERS AND CARDS */
[data-testid="stVerticalBlockBorderWrapper"] {
    background-color: rgba(36, 27, 64, 0.97) !important;
    border: 1px solid #8b5cf6 !important;
    border-radius: 12px !important;
}

[data-testid="stVerticalBlockBorderWrapper"] * {
    color: #ffffff !important;
}

/* =========================================
   IMPORTANT FIX: ALL SUCCESS / INFO / WARNING
   ========================================= */

[data-testid="stAlert"] {
    background-color: #241b40 !important;
    color: #ffffff !important;
    border: 1px solid #a78bfa !important;
    border-radius: 12px !important;
}

/* Alert inner backgrounds */
[data-testid="stAlert"] > div,
[data-testid="stAlert"] [data-testid="stAlertContent"],
[data-testid="stAlert"] [data-testid="stMarkdownContainer"] {
    background-color: transparent !important;
}

/* Alert text */
[data-testid="stAlert"] p,
[data-testid="stAlert"] span,
[data-testid="stAlert"] div,
[data-testid="stAlert"] li {
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
}

/* Alert icons */
[data-testid="stAlert"] svg {
    color: #ffffff !important;
    fill: #ffffff !important;
}

/* Streamlit status messages */
.stSuccess,
.stInfo,
.stWarning,
.stError {
    color: #ffffff !important;
}

/* PDF UPLOADER */
[data-testid="stFileUploader"] {
    background-color: #241b40 !important;
    border: 1px solid #8b5cf6 !important;
    border-radius: 12px !important;
    padding: 12px !important;
}

[data-testid="stFileUploader"] * {
    color: #ffffff !important;
}

[data-testid="stFileUploaderDropzone"] {
    background-color: #241b40 !important;
    border: 1px dashed #9b6dff !important;
}

/* EXPANDER */
[data-testid="stExpander"] {
    background-color: #241b40 !important;
    border: 1px solid #8b5cf6 !important;
    border-radius: 10px !important;
}

[data-testid="stExpander"] * {
    color: #ffffff !important;
}

/* RADIO BUTTONS */
[data-testid="stRadio"] label,
[data-testid="stRadio"] p {
    color: #ffffff !important;
}

/* SELECT BOX */
[data-baseweb="select"] > div {
    background-color: #241b40 !important;
    color: #ffffff !important;
}

[data-baseweb="select"] * {
    color: #ffffff !important;
}

/* METRICS */
[data-testid="stMetric"] {
    background-color: #241b40 !important;
    padding: 15px !important;
    border-radius: 12px !important;
    border: 1px solid #8b5cf6 !important;
}

[data-testid="stMetric"] * {
    color: #ffffff !important;
}

/* CAPTIONS */
[data-testid="stCaptionContainer"] * {
    color: #d8b4fe !important;
}

/* PROGRESS BAR */
.stProgress > div {
    background-color: #39265c !important;
}

.stProgress > div > div > div {
    background-color: #9333ea !important;
}

/* DIVIDER */
hr {
    border-color: #8b5cf6 !important;
}

/* FOOTER */
footer {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)


# =====================================================
# DATABASE
# =====================================================
create_database()


# =====================================================
# SESSION STATE
# =====================================================
defaults = {
    "logged_in": False,
    "auth_user": "",
    "quiz_history": [],
    "pdf_text": "",
    "pdf_pages": [],
    "pdf_hash": "",
    "index_ready": False,
    "summary": "",
    "flashcards": [],
    "quiz": [],
    "show_quiz": False,
    "quiz_submitted": False,
    "quiz_score": 0,
    "quiz_percentage": 0,
    "last_answer": ""
}

for key, value in defaults.items():

    if key not in st.session_state:
        st.session_state[key] = value


# =====================================================
# FOOTER
# =====================================================
def footer():

    st.divider()

    st.markdown(
        """
        <h3 style="text-align:center;color:white;">
            🎓 STUDYSPHERE AI
        </h3>

        <p style="text-align:center;color:#d8b4fe;">
            Learn Smarter. Grow Faster.
        </p>
        """,
        unsafe_allow_html=True
    )


# =====================================================
# PDF REQUIRED MESSAGE
# =====================================================
def pdf_required_message():

    st.markdown(
        """
        <div style="
            background-color:#241b40;
            color:#ffffff;
            padding:20px;
            border:1px solid #8b5cf6;
            border-radius:12px;
            text-align:center;
            font-size:18px;
            font-weight:bold;">

            📄 Please upload a PDF first.

        </div>
        """,
        unsafe_allow_html=True
    )


# =====================================================
# LOGIN AND SIGNUP
# =====================================================
if not st.session_state.logged_in:

    st.markdown(
        """
        <h1 style="text-align:center;color:white;">
            🎓 STUDYSPHERE AI
        </h1>

        <h4 style="text-align:center;color:#d8b4fe;">
            Your Personal AI Learning Companion
        </h4>

        <p style="text-align:center;color:white;">
            Learn Smarter. Grow Faster.
        </p>
        """,
        unsafe_allow_html=True
    )

    st.divider()

    login_tab, signup_tab = st.tabs(
        ["🔐 Login", "📝 Sign Up"]
    )

    with login_tab:

        st.subheader("Welcome Back!")

        with st.form("login_form"):

            username = st.text_input("Username")

            password = st.text_input(
                "Password",
                type="password"
            )

            login_button = st.form_submit_button("Login")

            if login_button:

                if username.strip() and password:

                    if login_user(username.strip(), password):

                        st.session_state.logged_in = True
                        st.session_state.auth_user = username.strip()

                        st.success("Login successful!")

                        st.rerun()

                    else:

                        st.error("Incorrect username or password.")

                else:

                    st.warning("Please enter username and password.")

    with signup_tab:

        st.subheader("Create Your Account")

        with st.form("signup_form"):

            new_username = st.text_input("Choose Username")

            new_password = st.text_input(
                "Create Password",
                type="password"
            )

            confirm_password = st.text_input(
                "Confirm Password",
                type="password"
            )

            signup_button = st.form_submit_button("Create Account")

            if signup_button:

                if not new_username.strip() or not new_password:

                    st.warning("Please fill all fields.")

                elif len(new_password) < 8:

                    st.warning(
                        "Password must contain at least 8 characters."
                    )

                elif new_password != confirm_password:

                    st.error("Passwords do not match.")

                else:

                    result = register_user(
                        new_username.strip(),
                        new_password
                    )

                    if result:

                        st.success(
                            "Account created successfully! Please Login."
                        )

                    else:

                        st.error("Username already exists.")

    footer()

    st.stop()


# =====================================================
# SIDEBAR
# =====================================================
with st.sidebar:

    st.title("🎓 STUDYSPHERE AI")

    st.write(
        f"Welcome, {st.session_state.auth_user}!"
    )

    st.divider()

    page = st.radio(
        "Navigation",
        [
            "Home",
            "AI Summaries",
            "Flashcards",
            "Quizzes",
            "Study Assistant",
            "Dashboard"
        ]
    )

    st.divider()

    if st.button("🚪 Logout"):

        st.session_state.logged_in = False
        st.session_state.auth_user = ""

        st.session_state.pdf_text = ""
        st.session_state.pdf_pages = []
        st.session_state.pdf_hash = ""
        st.session_state.index_ready = False

        st.session_state.summary = ""
        st.session_state.flashcards = []
        st.session_state.quiz = []
        st.session_state.quiz_history = []

        st.session_state.show_quiz = False
        st.session_state.quiz_submitted = False

        st.session_state.last_answer = ""

        st.rerun()


# =====================================================
# HOME
# =====================================================
if page == "Home":

    st.title("🌟 Welcome to Your Study Space")

    st.write(
        "Upload your study notes and let AI help you learn."
    )

    st.divider()

    st.subheader("🚀 Your AI Learning Tools")

    col1, col2, col3 = st.columns(3)

    with col1:

        with st.container(border=True):

            st.markdown("## 📝")

            st.subheader("AI Summaries")

            st.write("Easy study notes summaries.")

    with col2:

        with st.container(border=True):

            st.markdown("## 🃏")

            st.subheader("Smart Flashcards")

            st.write("Learn with smart flashcards.")

    with col3:

        with st.container(border=True):

            st.markdown("## 🧠")

            st.subheader("AI Quizzes")

            st.write("Test your knowledge.")

    st.markdown(
        """
        <div style="
            background-color:#241b40;
            color:white;
            padding:18px;
            border:1px solid #8b5cf6;
            border-radius:12px;
            text-align:center;
            font-size:18px;
            font-weight:bold;">

            💜 Upload your PDF and start your AI-powered learning journey!

        </div>
        """,
        unsafe_allow_html=True
    )


# =====================================================
# PDF UPLOAD AND RAG KNOWLEDGE BASE
# =====================================================
if page != "Home":

    st.subheader("📄 Upload Your Study PDF")

    uploaded_file = st.file_uploader(
        "Upload your study notes",
        type=["pdf"],
        key="study_pdf_uploader"
    )

    if uploaded_file is not None:

        try:

            file_hash = hashlib.sha256(
                uploaded_file.getvalue()
            ).hexdigest()

            if file_hash != st.session_state.pdf_hash:

                with st.spinner(
                    "Reading PDF and building AI knowledge base..."
                ):

                    pages = extract_pages(uploaded_file)

                    extracted_text = "\n".join(pages)

                    if extracted_text.strip():

                        success = build_index(pages)

                        if success:

                            st.session_state.pdf_text = extracted_text
                            st.session_state.pdf_pages = pages
                            st.session_state.pdf_hash = file_hash
                            st.session_state.index_ready = True

                            st.session_state.summary = ""
                            st.session_state.flashcards = []
                            st.session_state.quiz = []
                            st.session_state.last_answer = ""

                            st.success(
                                "PDF uploaded and RAG knowledge base created successfully!"
                            )

                            st.info(
                                f"📚 {len(pages)} PDF pages processed."
                            )

                        else:

                            st.error(
                                "Could not create the knowledge base."
                            )

                    else:

                        st.error(
                            "No readable text found in this PDF."
                        )

            else:

                st.success(
                    "Your PDF and knowledge base are ready!"
                )

        except Exception as e:

            st.error(
                f"PDF processing failed: {e}"
            )


# =====================================================
# AI SUMMARIES
# =====================================================
if page == "AI Summaries":

    st.title("📝 AI Summaries")

    if st.session_state.pdf_text:

        if st.button("✨ Generate AI Summary"):

            with st.spinner("Generating your summary..."):

                st.session_state.summary = generate_summary(
                    st.session_state.pdf_text
                )

        if st.session_state.summary:

            st.subheader("📚 Your Study Summary")

            with st.container(border=True):

                st.markdown(st.session_state.summary)

    else:

        pdf_required_message()


# =====================================================
# FLASHCARDS
# =====================================================
elif page == "Flashcards":

    st.title("🃏 Smart Flashcards")

    if st.session_state.pdf_text:

        if st.button("✨ Generate Flashcards"):

            with st.spinner("Creating your flashcards..."):

                st.session_state.flashcards = generate_flashcards(
                    st.session_state.pdf_text
                )

        cards = st.session_state.flashcards

        if isinstance(cards, list):

            for i, card in enumerate(cards):

                if not isinstance(card, dict):
                    continue

                with st.container(border=True):

                    st.subheader(
                        f"🃏 Flashcard {i + 1}"
                    )

                    st.markdown("### ❓ Question")

                    st.write(
                        card.get("question", "")
                    )

                    with st.expander("👀 Reveal Answer"):

                        st.markdown("### ✅ Answer")

                        st.write(
                            card.get("answer", "")
                        )

        elif cards:

            st.error(str(cards))

    else:

        pdf_required_message()


# =====================================================
# QUIZZES
# =====================================================
elif page == "Quizzes":

    st.title("🧠 AI Quizzes")

    if st.session_state.pdf_text:

        if st.button("✨ Generate New Quiz"):

            with st.spinner("Preparing your quiz..."):

                st.session_state.quiz = generate_quiz(
                    st.session_state.pdf_text
                )

                st.session_state.show_quiz = True
                st.session_state.quiz_submitted = False

        if st.session_state.show_quiz:

            quiz = st.session_state.quiz

            if isinstance(quiz, list) and quiz:

                if not st.session_state.quiz_submitted:

                    with st.form("quiz_form"):

                        st.subheader("Your AI Quiz")

                        answers = []

                        for i, q in enumerate(quiz):

                            st.markdown(
                                f"**Q{i + 1}. {q['question']}**"
                            )

                            selected = st.radio(
                                "Choose your answer:",
                                q["options"],
                                key=f"quiz_question_{i}"
                            )

                            answers.append(selected)

                            st.divider()

                        submitted = st.form_submit_button(
                            "Submit Quiz"
                        )

                    if submitted:

                        score = sum(
                            1
                            for i, q in enumerate(quiz)
                            if answers[i] == q["answer"]
                        )

                        percentage = (
                            score / len(quiz)
                        ) * 100

                        st.session_state.quiz_history.append({
                            "score": score,
                            "total": len(quiz),
                            "percentage": percentage
                        })

                        st.session_state.quiz_score = score
                        st.session_state.quiz_percentage = percentage
                        st.session_state.quiz_submitted = True

                        st.rerun()

                else:

                    score = st.session_state.quiz_score

                    percentage = st.session_state.quiz_percentage

                    st.success(
                        f"Your Score: {score}/{len(quiz)}"
                    )

                    st.metric(
                        "Your Percentage",
                        f"{percentage:.1f}%"
                    )

                    if percentage >= 80:

                        st.success("Excellent work! 🌟")

                    elif percentage >= 50:

                        st.info("Good effort! Keep practicing.")

                    else:

                        st.warning(
                            "Keep learning and try again!"
                        )

                    st.subheader("📖 Answer Review")

                    for i, q in enumerate(quiz):

                        with st.container(border=True):

                            st.markdown(
                                f"**Q{i + 1}. {q['question']}**"
                            )

                            st.write(
                                f"Correct Answer: {q['answer']}"
                            )

                            st.write(
                                q.get(
                                    "explanation",
                                    "Review your study notes."
                                )
                            )

            else:

                st.error(
                    str(quiz) if quiz
                    else "Quiz could not be generated. Please try again."
                )

    else:

        pdf_required_message()


# =====================================================
# RAG STUDY ASSISTANT
# =====================================================
elif page == "Study Assistant":

    st.title("💬 AI Study Assistant")

    st.write(
        "Ask questions about your uploaded study notes."
    )

    if (
        st.session_state.pdf_text
        and st.session_state.index_ready
    ):

        st.success(
            "🟢 RAG Knowledge Base is ready!"
        )

        question = st.text_input(
            "Enter your question:",
            key="rag_question"
        )

        if st.button("🤖 Ask AI"):

            if question.strip():

                with st.spinner(
                    "Searching your notes and generating an answer..."
                ):

                    try:

                        retrieved_chunks = search_index(
                            question,
                            top_k=4
                        )

                        if retrieved_chunks:

                            answer = ask_question_rag(
                                question,
                                retrieved_chunks
                            )

                            st.session_state.last_answer = answer

                            if (
                                "not available in your study notes"
                                not in answer.lower()
                            ):

                                source_pages = sorted(
                                    set(
                                        item["page"]
                                        for item in retrieved_chunks
                                    )
                                )

                                st.session_state.last_answer += (
                                    "\n\n**Retrieved PDF pages:** "
                                    + ", ".join(
                                        map(str, source_pages)
                                    )
                                )

                        else:

                            st.session_state.last_answer = (
                                "This information is not available in your study notes."
                            )

                    except Exception as e:

                        st.error(
                            f"Unable to answer: {e}"
                        )

            else:

                st.warning(
                    "Please enter your question."
                )

        if st.session_state.last_answer:

            st.subheader("🤖 AI Answer")

            with st.container(border=True):

                st.markdown(
                    st.session_state.last_answer
                )

    else:

        pdf_required_message()


# =====================================================
# DASHBOARD
# =====================================================
elif page == "Dashboard":

    st.title("📊 Study Progress Dashboard")

    history = st.session_state.quiz_history

    if history:

        total_attempts = len(history)

        average_score = (
            sum(
                item["percentage"]
                for item in history
            ) / total_attempts
        )

        best_score = max(
            item["percentage"]
            for item in history
        )

        col1, col2, col3 = st.columns(3)

        with col1:

            st.metric(
                "Quizzes Attempted",
                total_attempts
            )

        with col2:

            st.metric(
                "Average Score",
                f"{average_score:.1f}%"
            )

        with col3:

            st.metric(
                "Best Score",
                f"{best_score:.1f}%"
            )

        st.divider()

        st.subheader("📈 Quiz Performance")

        for i, item in enumerate(history):

            percentage = max(
                0,
                min(100, int(item["percentage"]))
            )

            st.write(f"Quiz {i + 1}")

            st.progress(percentage)

            st.write(
                f"Score: {item['score']}/{item['total']} "
                f"({item['percentage']:.1f}%)"
            )

            st.divider()

    else:

        st.info(
            "Complete your first quiz to track your progress."
        )


# =====================================================
# FOOTER
# =====================================================
footer()