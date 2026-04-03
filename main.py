from crew import CrewBuilder

if __name__ == "__main__":
    crew = CrewBuilder().build("Internet of things")
    result = crew.kickoff()
    print("\nFinal Result:\n")
    print(result)