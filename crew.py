from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent
from typing import List
from .tools.startup_selection_tool import StartupSelectionTool
from .tools.web_search_adapter import WebsiteSearchAdapterTool
from .tools.csv_comparison_tool import CsvComparisonTool
from .tools.newsletter_generator_tool import NewsletterGeneratorTool
try:
    # Real web tools that do not require Serper or a C++ compiler
    from crewai_tools import WebsiteSearchTool, ScrapeWebsiteTool  # type: ignore
    WEB_TOOLS_AVAILABLE = True
except Exception:
    WEB_TOOLS_AVAILABLE = False

# If you want to run a snippet of code before or after the crew starts,
# you can use the @before_kickoff and @after_kickoff decorators
# https://docs.crewai.com/concepts/crews#example-crew-class-with-decorators

@CrewBase
class ChallengeNvidia():
    """ChallengeNvidia crew"""

    agents: List[BaseAgent]
    tasks: List[Task]

    @agent
    def researcher(self) -> Agent:
        return Agent(
            config=self.agents_config['researcher'], 
            verbose=True,
            tools=[
                WebsiteSearchAdapterTool(),
                *([WebsiteSearchTool(), ScrapeWebsiteTool()] if WEB_TOOLS_AVAILABLE else [])
            ]
        
        )


    @task
    def research_task(self) -> Task:
        return Task(
            config=self.tasks_config['research_task'], 
        )


    @agent
    def startup_curator(self) -> Agent:
        return Agent(
            config=self.agents_config['startup_curator'],
            verbose=True,
            tools=[StartupSelectionTool()],
        )

    @agent
    def newsletter_analyst(self) -> Agent:
        return Agent(
            config=self.agents_config['newsletter_analyst'],
            verbose=True,
            tools=[CsvComparisonTool(), NewsletterGeneratorTool()],
        )


    @task
    def startup_selection_task(self) -> Task:
        return Task(
            config=self.tasks_config['startup_selection_task'],
            # This task depends on research_task output
            # The framework will pass previous results to the next task
        )

    @task
    def newsletter_generation_task(self) -> Task:
        return Task(
            config=self.tasks_config['newsletter_generation_task'],
            # This task depends on startup_selection_task output
            # The framework will pass previous results to the next task
        )

    @crew
    def crew(self) -> Crew:
        """Creates the ChallengeNvidia crew"""
        # To learn how to add knowledge sources to your crew, check out the documentation:
        # https://docs.crewai.com/concepts/knowledge#what-is-knowledge

        return Crew(
            agents=self.agents, # Automatically created by the @agent decorator
            tasks=self.tasks, # Automatically created by the @task decorator
            process=Process.sequential,
            verbose=True,
        )
