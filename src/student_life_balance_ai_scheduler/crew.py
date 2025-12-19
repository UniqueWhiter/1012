import os

from crewai import LLM
from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai_tools import (
	OCRTool,
	FileReadTool,
	PDFSearchTool,
	CSVSearchTool
)





@CrewBase
class StudentLifeBalanceAiSchedulerCrew:
    """StudentLifeBalanceAiScheduler crew"""

    
    @agent
    def schedule_scanner_and_analyzer(self) -> Agent:
        
        return Agent(
            config=self.agents_config["schedule_scanner_and_analyzer"],
            
            
            tools=[				OCRTool(),
				FileReadTool()],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            max_execution_time=None,
            llm=LLM(
                model="openai/gpt-4o-mini",
                temperature=0.7,
            ),
            
        )
    
    @agent
    def task_categorizer_and_evaluator(self) -> Agent:
        
        return Agent(
            config=self.agents_config["task_categorizer_and_evaluator"],
            
            
            tools=[],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            max_execution_time=None,
            llm=LLM(
                model="openai/gpt-4o-mini",
                temperature=0.7,
            ),
            
        )
    
    @agent
    def priority_calculator_and_scheduler(self) -> Agent:
        
        return Agent(
            config=self.agents_config["priority_calculator_and_scheduler"],
            
            
            tools=[],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            max_execution_time=None,
            llm=LLM(
                model="openai/gpt-4o-mini",
                temperature=0.7,
            ),
            
        )
    
    @agent
    def student_life_balance_coordinator(self) -> Agent:
        
        return Agent(
            config=self.agents_config["student_life_balance_coordinator"],
            
            
            tools=[],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            max_execution_time=None,
            llm=LLM(
                model="openai/gpt-4o-mini",
                temperature=0.7,
            ),
            
        )
    
    @agent
    def pdf_planning_reader(self) -> Agent:
        
        embedding_config_pdfsearchtool = dict(
            llm=dict(
                provider="",
                config=dict(
                    model="",
                ),
            ),
            embedder=dict(
                provider="",
                config=dict(
                    model="",
                ),
            ),
        )
        
        return Agent(
            config=self.agents_config["pdf_planning_reader"],
            
            
            tools=[				PDFSearchTool(config=embedding_config_pdfsearchtool)],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            max_execution_time=None,
            llm=LLM(
                model="openai/gpt-4o-mini",
                temperature=0.7,
            ),
            
        )
    
    @agent
    def csv_planning_reader(self) -> Agent:
        
        embedding_config_csvsearchtool = dict(
            llm=dict(
                provider="",
                config=dict(
                    model="",
                ),
            ),
            embedder=dict(
                provider="",
                config=dict(
                    model="",
                ),
            ),
        )
        
        return Agent(
            config=self.agents_config["csv_planning_reader"],
            
            
            tools=[				CSVSearchTool(config=embedding_config_csvsearchtool)],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            max_execution_time=None,
            llm=LLM(
                model="openai/gpt-4o-mini",
                temperature=0.7,
            ),
            
        )
    
    @agent
    def json_task_processor(self) -> Agent:
        
        return Agent(
            config=self.agents_config["json_task_processor"],
            
            
            tools=[				FileReadTool()],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            max_execution_time=None,
            llm=LLM(
                model="openai/gpt-4o-mini",
                temperature=0.7,
            ),
            
        )
    

    
    @task
    def extract_pdf_planning_data(self) -> Task:
        return Task(
            config=self.tasks_config["extract_pdf_planning_data"],
            markdown=False,
            
            
        )
    
    @task
    def process_csv_planning_data(self) -> Task:
        return Task(
            config=self.tasks_config["process_csv_planning_data"],
            markdown=False,
            
            
        )
    
    @task
    def process_new_json_task(self) -> Task:
        return Task(
            config=self.tasks_config["process_new_json_task"],
            markdown=False,
            
            
        )
    
    @task
    def analyze_current_schedule(self) -> Task:
        return Task(
            config=self.tasks_config["analyze_current_schedule"],
            markdown=False,
            
            
        )
    
    @task
    def categorize_and_evaluate_new_task(self) -> Task:
        return Task(
            config=self.tasks_config["categorize_and_evaluate_new_task"],
            markdown=False,
            
            
        )
    
    @task
    def calculate_priority_score_and_optimal_timing(self) -> Task:
        return Task(
            config=self.tasks_config["calculate_priority_score_and_optimal_timing"],
            markdown=False,
            
            
        )
    
    @task
    def create_optimized_student_schedule(self) -> Task:
        return Task(
            config=self.tasks_config["create_optimized_student_schedule"],
            markdown=False,
            
            
        )
    

    @crew
    def crew(self) -> Crew:
        """Creates the StudentLifeBalanceAiScheduler crew"""
        return Crew(
            agents=self.agents,  # Automatically created by the @agent decorator
            tasks=self.tasks,  # Automatically created by the @task decorator
            process=Process.sequential,
            verbose=True,
        )

    def _load_response_format(self, name):
        with open(os.path.join(self.base_directory, "config", f"{name}.json")) as f:
            json_schema = json.loads(f.read())

        return SchemaConverter.build(json_schema)
