from crewai import LLM, Agent, Task, Crew, Process
from tools import weather_alerts, weather_forecast

# ✅ LLM SETUP (THIS WAS MISSING)
llm = LLM(
    model="gemini/gemini-2.5-flash",
    api_key=""   # uses GOOGLE_API_KEY automatically
)

router = Agent(
    role="Weather Router",
    goal="Route weather queries to correct tools",
    backstory="Expert weather assistant",
    tools=[weather_alerts, weather_forecast],
    llm=llm,   # 👈 HERE
    verbose=True
)

analyst = Agent(
    role="Weather Analyst",
    goal="Turn raw weather data into insights",
    backstory="Meteorology expert",
    llm=llm,   # 👈 HERE
    verbose=True
)

task1 = Task(
    description="Get weather alerts for CA and summarize risk",
    agent=router,
    expected_output="Raw structured alerts"
)

task2 = Task(
    description="Turn weather data into a human-friendly summary",
    agent=analyst,
    expected_output="Simple weather briefing"
)

crew = Crew(
    agents=[router, analyst],
    tasks=[task1, task2],
    process=Process.sequential
)

if __name__ == "__main__":
    result = crew.kickoff()
    print(result)