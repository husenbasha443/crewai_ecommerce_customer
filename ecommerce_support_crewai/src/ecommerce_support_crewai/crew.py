from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent
from typing import List

@CrewBase
class EcommerceSupportCrewai():
    """EcommerceSupportCrewai crew"""

    agents: List[BaseAgent]
    tasks: List[Task]

    agents_config = "config/agents.yaml"
    tasks_config = "config/tasks.yaml"

    @agent
    def order_support_agent(self) -> Agent:
        return Agent(
            config=self.agents_config['order_support_agent'], 
            verbose=True
        )

    @agent
    def refund_agent(self) -> Agent:
        return Agent(
            config=self.agents_config['refund_agent'],
            verbose=True
        )
    @agent
    def feedback_agent(self) -> Agent:
        return Agent(
            config=self.agents_config['feedback_agent'],
            verbose=True
        )

    @task
    def collect_support_task(self) -> Task:
        return Task(
            config=self.tasks_config['collect_support_task'], 
        )

    @task
    def refund_task(self) -> Task:
        return Task(
            config=self.tasks_config['refund_task'],
            output_file='report.md'
        )

    @task
    def feedback_task(self) -> Task:
        return Task(
            config=self.tasks_config['feedback_task'],
            output_file='blog/blog_report.md'
        )

    @crew
    def crew(self) -> Crew:
        """Creates the EcommerceSupportCrewai crew"""

        return Crew(
            agents=self.agents, 
            tasks=self.tasks,
            process=Process.sequential,
            verbose=True,
            track=True
        )
