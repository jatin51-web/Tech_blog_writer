from crewai import Agent




class CustomAgents:
    def __init__(self):
        self.llm = "gemini/gemini-2.5-flash"
    
    def research_agent(self, field):
        # search_tool = ScrapeWebsiteTool()
        return Agent(
            role="Tech Researcher",
            goal=f'Find latest advancement and innovation in the field of {field} ',
            backstory="You are an expert in Techechnology with a its importance in present or how it will be future  or trending.",
            llm=self.llm,  # LiteLLM format
            verbose=True
        )
    def writing_agent(self):
        return Agent(
            role="Tech  Writer",
            goal="Write a comprehensive article on a Techonogial advancement or innovation",
            backstory="You are a skilled writer with expertise in Tech topics.",
            llm=self.llm,  # LiteLLM format
            verbose=True
        )
    def review_agent(self):
        return Agent(
            role="Tech Reviewer",
            goal="Review the article for accuracy and clarity",
            backstory="You are an experienced editor with a keen eye for detail.",
            llm=self.llm,  # LiteLLM format
            verbose=True
        )