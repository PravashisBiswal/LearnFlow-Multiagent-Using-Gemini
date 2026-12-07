from crewai import Agent
from config import SERPER_API_KEY
from crewai_tools import SerperDevTool
from crewai import LLM
from config import GEMINI_API_KEY

search_tool=SerperDevTool(api_key=SERPER_API_KEY)

llm=LLM(
     model="gemini-3.5-flash-lite",
     google_api_key=GEMINI_API_KEY,
     tempearture=0
)

researcher=Agent(
     role="Researcher",
     goal="Find the Accurate and important information about the given topic ",
     backstory="You are an expert researcher who finds the useful information from the web.",
     llm=llm,
     tools=[search_tool],
     verbose=True
)
teacher=Agent(
     role="Teacher",
     goal="Explain concept clearly step by step with example ",
     backstory="You are an experience teacher who makes different topic understandable ",
     llm=llm,
     verbose=True
)
simplifier=Agent(
     role="Simplifire",
     goal="Convert complex explaination in to very simple language",
     backstory="You are an expert in explaining difficult concepts to beginner",
     llm=llm,
     verbose=True
)
student=Agent(
     role="student",
     goal="Prapare short and useful study notes",
     backstory="You are a dedicated student who creates organized revision notes.",
     llm=llm,
     verbose=True
)
examiner=Agent(
     role="Examiner",
     goal="Create questions to test students understandings",
     backstory="You are an examiner who creates eduactional practice questions.",
     llm=llm,
     verbose=True
)