
import streamlit as st
from crew import generate_learning_material

# ==================================================
# PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="LearnFlow AI",
    page_icon="🎓",
    layout="wide"
)

# ==================================================
# SESSION STATE
# ==================================================

if "learning_result" not in st.session_state:
    st.session_state.learning_result = None

if "topic" not in st.session_state:
    st.session_state.topic = ""

if "page" not in st.session_state:
    st.session_state.page = "Home"


# ==================================================
# CUSTOM CSS
# ==================================================

st.markdown("""
<style>

.stApp {
    background:
        radial-gradient(circle at 10% 10%, #363536, transparent 35%),
        radial-gradient(circle at 90% 80%, #181818, transparent 40%),
        linear-gradient(135deg, #010101, #181818, #363536);
    color: #fbfbfb;
}

#MainMenu, footer {
    visibility: hidden;
}

header[data-testid="stHeader"] {
    background: transparent;
}

.block-container {
    max-width: 1200px;
    padding-top: 2rem;
    padding-bottom: 4rem;
}

/* SIDEBAR */

section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #010101, #181818, #363536);
    border-right: 1px solid #363536;
}

.sidebar-title {
    text-align: center;
    font-size: 27px;
    font-weight: 800;
    color: #fbfbfb;
    padding-top: 20px;
}

.sidebar-subtitle {
    text-align: center;
    color: #7a7b7f;
    font-size: 12px;
    margin: 8px 0 25px;
}

section[data-testid="stSidebar"] div[role="radiogroup"] {
    gap: 12px;
}

section[data-testid="stSidebar"] div[role="radiogroup"] label {
    background: linear-gradient(120deg, #181818, #363536);
    border: 1px solid #363536;
    border-radius: 12px;
    padding: 12px 15px;
    transition: 0.3s;
}

section[data-testid="stSidebar"] div[role="radiogroup"] label:hover {
    background: linear-gradient(120deg, #363536, #7a7b7f);
    border-color: #fbfbfb;
}

/* HERO */

.hero {
    background:
        radial-gradient(circle at top right, #363536, transparent 55%),
        linear-gradient(135deg, #181818, #010101);
    border: 1px solid #7a7b7f;
    border-radius: 24px;
    padding: 45px 30px;
    text-align: center;
    margin-bottom: 35px;
}

.hero-tag {
    display: inline-block;
    background: linear-gradient(120deg, #363536, #7a7b7f);
    color: #fbfbfb;
    padding: 8px 17px;
    border-radius: 30px;
    font-size: 12px;
    letter-spacing: 1px;
    margin-bottom: 18px;
}

.hero h1 {
    color: #fbfbfb;
    font-size: 43px;
    font-weight: 800;
    margin-bottom: 12px;
}

.hero p {
    color: #e9e8ec;
    font-size: 16px;
    line-height: 1.7;
}

/* SECTION TITLE */

.section-title {
    color: #fbfbfb;
    font-size: 24px;
    font-weight: 700;
    margin: 30px 0 20px;
}

/* AGENT CARDS */

.agent-card {
    background: linear-gradient(145deg, #363536, #181818 60%, #010101);
    border: 1px solid #7a7b7f;
    border-radius: 17px;
    padding: 22px 17px;
    min-height: 155px;
    margin-bottom: 15px;
    transition: 0.3s;
}

.agent-card:hover {
    border-color: #fbfbfb;
    transform: translateY(-4px);
}

.agent-card h4 {
    color: #fbfbfb;
    font-size: 17px;
    margin-bottom: 12px;
}

.agent-card p {
    color: #e9e8ec;
    font-size: 13px;
    line-height: 1.7;
}

/* INPUT */

.stTextInput input {
    background: linear-gradient(120deg, #181818, #363536) !important;
    color: #fbfbfb !important;
    border: 1px solid #7a7b7f !important;
    border-radius: 12px !important;
    padding: 14px !important;
}

.stTextInput input::placeholder {
    color: #e9e8ec !important;
}

/* BUTTON */

.stButton button,
.stFormSubmitButton button {
    background: linear-gradient(110deg, #7a7b7f, #363536, #181818);
    color: #fbfbfb;
    border: 1px solid #7a7b7f;
    border-radius: 12px;
    padding: 12px 22px;
    font-weight: 700;
    transition: 0.3s;
}

.stButton button:hover,
.stFormSubmitButton button:hover {
    background: linear-gradient(110deg, #fbfbfb, #e9e8ec);
    color: #010101;
    border-color: #fbfbfb;
}

/* ANSWER CARDS */

div[data-testid="stVerticalBlockBorderWrapper"] {
    background: linear-gradient(145deg, #363536, #181818 55%, #010101);
    border: 1px solid #7a7b7f;
    border-radius: 18px;
    padding: 18px;
    margin-bottom: 18px;
}

/* TEXT */

.stMarkdown,
.stMarkdown p,
.stMarkdown li {
    color: #e9e8ec;
    line-height: 1.7;
}

.stMarkdown h1,
.stMarkdown h2,
.stMarkdown h3,
.stMarkdown h4 {
    color: #fbfbfb;
}

/* ABOUT CARDS */

.about-card {
    background: linear-gradient(135deg, #363536, #181818, #010101);
    border: 1px solid #7a7b7f;
    border-radius: 18px;
    padding: 25px;
    margin-bottom: 20px;
    transition: 0.3s;
}

.about-card:hover {
    border-color: #fbfbfb;
    transform: translateY(-3px);
}

.about-card h3 {
    color: #fbfbfb;
    font-size: 20px;
    margin-bottom: 15px;
}

.about-card p {
    color: #e9e8ec;
    font-size: 14px;
    line-height: 1.8;
}

hr {
    border-color: #363536;
}

.footer {
    text-align: center;
    color: #7a7b7f;
    font-size: 12px;
    margin-top: 45px;
}

</style>
""", unsafe_allow_html=True)


# ==================================================
# SIDEBAR
# ==================================================

with st.sidebar:

    st.markdown("""
    <div class="sidebar-title">🎓 LearnFlow AI</div>
    <div class="sidebar-subtitle">
        Your Intelligent Learning Companion
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    # NORMAL NAVIGATION BUTTONS

    if st.button("🏠 Home", use_container_width=True):
        st.session_state.page = "Home"

    if st.button("ℹ️ About", use_container_width=True):
        st.session_state.page = "About"

    st.divider()

    st.markdown("""
    <div style="text-align:center;color:#7a7b7f;font-size:12px;padding:15px;">
        Powered by CrewAI + Gemini
    </div>
    """, unsafe_allow_html=True)



# ==================================================
# HOME PAGE
# ==================================================

if st.session_state.page == "Home":

    st.markdown("""
    <div class="hero">
        <div class="hero-tag">MULTI-AGENT LEARNING SYSTEM</div>
        <h1>Discover. Learn. Grow.</h1>
        <p>
            Learn any topic with five specialized AI agents
            working together.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="section-title">Meet Your AI Learning Team</div>
    """, unsafe_allow_html=True)

    agents = [
        ("🔎 Researcher", "Finds accurate information and important points from the web."),
        ("👨‍🏫 Teacher", "Explains concepts step by step with real-world examples."),
        ("✨ Simplifier", "Converts complex explanations into beginner-friendly language."),
        ("📝 Student", "Creates organized notes for quick revision."),
        ("🎯 Examiner", "Generates practice questions and correct answers.")
    ]

    # First three agent cards

    cols = st.columns(3)

    for col, (name, description) in zip(cols, agents[:3]):
        with col:
            st.markdown(f"""
            <div class="agent-card">
                <h4>{name}</h4>
                <p>{description}</p>
            </div>
            """, unsafe_allow_html=True)

    # Remaining two agent cards

    cols = st.columns(2)

    for col, (name, description) in zip(cols, agents[3:]):
        with col:
            st.markdown(f"""
            <div class="agent-card">
                <h4>{name}</h4>
                <p>{description}</p>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("""
    <div class="section-title">
        What do you want to learn today?
    </div>
    """, unsafe_allow_html=True)

    with st.form("learning_form"):

        topic = st.text_input(
            "Enter your topic",
            placeholder="Example: Artificial Intelligence, RAG, Python..."
        )

        submit = st.form_submit_button(
            "Generate Learning Material 🚀",
            use_container_width=True
        )

    # Generate learning material

    if submit:

        if not topic.strip():
            st.warning("Please enter a topic first.")

        else:

            st.session_state.topic = topic.strip()
            st.session_state.learning_result = None

            try:

                with st.spinner(
                    "Your five AI agents are working together..."
                ):

                    result = generate_learning_material(
                        st.session_state.topic
                    )

                    st.session_state.learning_result = result

                st.success("Your learning material is ready!")

            except Exception as e:
                st.error(f"Something went wrong: {e}")

    # Display learning results

    if st.session_state.learning_result is not None:

        st.divider()

        st.markdown(
            f"""
            <div class="section-title">
                📚 Learning Results: {st.session_state.topic}
            </div>
            """,
            unsafe_allow_html=True
        )

        result = st.session_state.learning_result
        task_outputs = getattr(result, "tasks_output", [])

        if task_outputs and len(task_outputs) >= 5:

            output_titles = [
                "🔎 Research Findings",
                "👨‍🏫 Teacher's Explanation",
                "✨ Beginner-Friendly Explanation",
                "📝 Study Notes",
                "🎯 Practice Questions"
            ]

            output_descriptions = [
                "Information collected by the Researcher Agent",
                "Step-by-step teaching by the Teacher Agent",
                "Simplified material from the Simplifier Agent",
                "Revision notes prepared by the Student Agent",
                "Practice questions prepared by the Examiner Agent"
            ]

            for index in range(5):

                raw_output = getattr(
                    task_outputs[index],
                    "raw",
                    str(task_outputs[index])
                )

                with st.container(border=True):

                    st.subheader(output_titles[index])
                    st.caption(output_descriptions[index])
                    st.markdown(raw_output)

        else:

            with st.container(border=True):
                st.subheader("📚 Complete Learning Material")
                st.markdown(
                    getattr(result, "raw", str(result))
                )


# ==================================================
# ABOUT PAGE
# ==================================================

elif st.session_state.page == "About":

    st.markdown("""
    <div class="hero">
        <div class="hero-tag">ABOUT THE PROJECT</div>
        <h1>LearnFlow AI</h1>
        <p>
            An intelligent multi-agent learning assistant
            powered by CrewAI and Gemini.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="section-title">About LearnFlow AI</div>

    <div class="about-card">
        <h3>⚙️ Multi-Agent Architecture</h3>
        <p>
            LearnFlow AI uses five specialized agents.
            Each agent performs a specific task and passes
            its output to the next agent.
        </p>
        <p>
            The entire workflow is organized using
            CrewAI's Sequential Process.
        </p>
    </div>

    <div class="about-card">
        <h3>🧠 Technologies Used</h3>
        <p>
            <b>Framework:</b> CrewAI<br>
            <b>LLM:</b> Google Gemini<br>
            <b>Web Search:</b> Serper API<br>
            <b>Frontend:</b> Streamlit<br>
            <b>Language:</b> Python
        </p>
    </div>

    <div class="about-card">
        <h3>🎯 Project Objective</h3>
        <p>
            To make learning easier by combining web research,
            teaching, simplification, note preparation,
            and practice questions into one automated workflow.
        </p>
    </div>
    """, unsafe_allow_html=True)


# ==================================================
# FOOTER
# ==================================================

st.markdown("""
<div class="footer">
    LearnFlow AI | Built with Python, CrewAI and Gemini
</div>
""", unsafe_allow_html=True)
