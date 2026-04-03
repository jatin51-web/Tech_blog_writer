from crewai import Task


class CustomTasks:
    def research_task(self, agent):
        return Task(
               description="Research the latest developments  and innovation in  Tech and compile a list of top 5 innovation.",
               agent=agent,
               expected_output="A bullet point summary of the top 5 Innovations."
        )
    
    def writing_task(self, agent):
        return Task(
               description="Write a detailed article one of topic , incorporating the latest research findings.",
               agent=agent,
               expected_output="A comprehensive article on Tech innovation."
        )
    
    def review_task(self, agent):
        return Task(
               description="Review the article for accuracy, clarity, and completeness.",
               agent=agent,
               expected_output="A feedback report highlighting areas for improvement"
        )