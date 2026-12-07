# 🎓 LearnFlow AI – Multi-Agent Learning Assistant

**Discover. Learn. Grow.**

LearnFlow AI is an intelligent learning assistant built using **CrewAI, Google Gemini, Serper API, and Streamlit**. It uses a team of five specialized AI agents to transform a learning topic into structured educational content, beginner-friendly explanations, revision notes, and practice questions.

## 🚀 Project Overview

Learning a new topic can be difficult when information is scattered across different sources. LearnFlow AI simplifies this process by using a multi-agent workflow.

You enter a topic, and five AI agents collaborate sequentially to create a complete learning experience.

## 🤖 AI Agents

| Agent | Responsibility |
|---|---|
| 🔍 Researcher | Searches the web and gathers relevant information about the topic. |
| 👨‍🏫 Teacher | Explains the topic step by step with examples. |
| 💡 Simplifier | Converts complex concepts into beginner-friendly explanations. |
| 📝 Student | Creates structured revision notes and key takeaways. |
| 🎯 Examiner | Generates practice questions to test your understanding. |

## ⚙️ How It Works

The project uses CrewAI's **Sequential Process** to coordinate the five agents.

```text
          User Input
               |
               v
       Researcher Agent
               |
               v
         Teacher Agent
               |
               v
       Simplifier Agent
               |
               v
         Student Agent
               |
               v
        Examiner Agent
               |
               v
      Complete Learning
          Materials
```

Each agent completes its task and passes its output to the next agent.

## 🛠️ Technologies Used

- **Python** – Core programming language
- **CrewAI** – Multi-agent orchestration framework
- **Google Gemini** – Large language model
- **Serper API** – Web search integration
- **Streamlit** – Interactive web application
- **Python-dotenv** – Environment variable management

## 📂 Project Structure

```text
LearnFlow-AI/
│
├── app.py              # Streamlit user interface
├── agent.py            # AI agent definitions
├── tasks.py            # Agent task definitions
├── crew.py             # Crew orchestration
├── config.py           # LLM configuration
├── requirements.txt    # Project dependencies
├── .env                # API keys (not committed)
└── README.md           # Project documentation
```

## 💻 Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/PravashisBiswal/LearnFlow-Multiagent-Using-Gemini.git
```

### 2. Navigate to the Project Folder

```bash
cd LearnFlow-Multiagent-Using-Gemini
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure API Keys

Create a `.env` file in the project root directory:

```env
GEMINI_API_KEY=your_gemini_api_key
SERPER_API_KEY=your_serper_api_key
```

Get your API keys:

- [Google AI Studio – Gemini API](https://aistudio.google.com/)
- [Serper – Search API](https://serper.dev/)

### 6. Run the Application

```bash
streamlit run app.py
```

The application will open in your browser.

## ✨ Key Features

- Multi-agent collaboration using CrewAI
- Automated web research
- Step-by-step topic explanations
- Beginner-friendly concept simplification
- Automatically generated revision notes
- AI-generated practice questions
- Interactive Streamlit dashboard
- Sequential task execution with agent coordination

## 🎯 Project Objective

The main objective of LearnFlow AI is to demonstrate how multiple specialized AI agents can collaborate to solve a real-world problem.

Instead of depending on a single AI response, this project distributes learning tasks among specialized agents to create a structured and comprehensive learning experience.

## 🔮 Future Improvements

- Save learning history using SQLite
- Export notes as PDF
- Add user progress tracking
- Generate quizzes with interactive scoring
- Support multiple languages
- Add personalized learning paths

## 👨‍💻 Developer

**Pravashis Biswal**

- [GitHub](https://github.com/PravashisBiswal)
- [LinkedIn](https://linkedin.com/in/pravashisbiswal)

---

⭐ If you find this project useful, consider giving the repository a star!

**Built with Python, CrewAI, Gemini, and Streamlit.**
