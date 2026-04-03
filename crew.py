from crewai import Crew
from agents import CustomAgents
from tasks  import CustomTasks

import os
from dotenv import load_dotenv
import litellm


load_dotenv()

litellm.gemini_config = {"api_key": os.getenv("GEMINI_API_KEY")}

class CrewBuilder:

    def build(self, tech_field):

       
        agents = CustomAgents()
        tasks = CustomTasks()

        researcher = agents.research_agent(tech_field)
        writer = agents.writing_agent()
        reviewer = agents.review_agent()

        reseaching = tasks.research_task(researcher)
        writing = tasks.writing_task(writer)
        reviewing = tasks.review_task(reviewer)


        return Crew(
            agents=[researcher, writer ],
            tasks =[reseaching, writing ],
            verboese=True,

        )
