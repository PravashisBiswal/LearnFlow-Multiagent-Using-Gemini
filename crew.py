
from crewai import Crew, Process

from agent import (
    researcher,
    teacher,
    simplifier,
    student,
    examiner
)

from tasks import (
    research_task,
    teaching_task,
    simplification_task,
    notes_task,
    exam_task
)


# --------------------------------
# CREATE CREW
# --------------------------------

learning_crew = Crew(

    agents=[
        researcher,
        teacher,
        simplifier,
        student,
        examiner
    ],

    tasks=[
        research_task,
        teaching_task,
        simplification_task,
        notes_task,
        exam_task
    ],

    process=Process.sequential,

    verbose=True
)


# --------------------------------
# EXECUTE CREW
# --------------------------------

def generate_learning_material(topic):

    result = learning_crew.kickoff(
        inputs={
            "topic": topic
        }
    )

    return result
