
from crewai import Task

from agent import (
    researcher,
    teacher,
    simplifier,
    student,
    examiner
)


# --------------------------------
# TASK 1: RESEARCH
# --------------------------------

research_task = Task(
    description="""
    Research the topic: {topic}

    Find three important points about the topic.
    Focus on accurate and useful information.
    Use web search to collect relevant information.
    """,

    expected_output="""
    Three important points about the topic
    with clear and concise explanations.
    """,

    agent=researcher
)


# --------------------------------
# TASK 2: TEACHING
# --------------------------------

teaching_task = Task(
    description="""
    Explain the topic: {topic}

    Use the research findings from the previous task.
    Explain the concept step by step.
    Include simple real-world examples.
    """,

    expected_output="""
    A detailed step-by-step explanation
    with easy examples.
    """,

    agent=teacher,
    context=[research_task]
)


# --------------------------------
# TASK 3: SIMPLIFICATION
# --------------------------------

simplification_task = Task(
    description="""
    Simplify the explanation of {topic}.

    Use the teacher's explanation.
    Convert difficult words into simple language.
    Explain the concept for a complete beginner.
    """,

    expected_output="""
    A beginner-friendly explanation
    using very simple language.
    """,

    agent=simplifier,
    context=[teaching_task]
)


# --------------------------------
# TASK 4: STUDY NOTES
# --------------------------------

notes_task = Task(
    description="""
    Prepare short study notes about {topic}.

    Use the simplified explanation.
    Include important definitions and key points.
    Organize the notes using headings and bullet points.
    """,

    expected_output="""
    Well-organized and short study notes
    suitable for revision.
    """,

    agent=student,
    context=[simplification_task]
)


# --------------------------------
# TASK 5: EXAMINATION
# --------------------------------

exam_task = Task(
    description="""
    Create three practice questions about {topic}.

    Use the learning material from the previous tasks.
    Questions should test basic understanding.
    Include the correct answers separately.
    """,

    expected_output="""
    Three questions with their correct answers.
    """,

    agent=examiner,
    context=[notes_task]
)
