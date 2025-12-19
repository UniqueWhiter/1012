#!/usr/bin/env python
import sys
from student_life_balance_ai_scheduler.crew import StudentLifeBalanceAiSchedulerCrew

# This main file is intended to be a way for your to run your
# crew locally, so refrain from adding unnecessary logic into this file.
# Replace with inputs you want to test with, it will automatically
# interpolate any tasks and agents information

def run():
    """
    Run the crew.
    """
    inputs = {
        'student_name': 'sample_value',
        'pdf_planning_path': 'sample_value',
        'csv_planning_path': 'sample_value',
        'json_task_path': 'sample_value',
        'new_task_description': 'sample_value',
        'module_name': 'sample_value',
        'task_deadline': 'sample_value'
    }
    StudentLifeBalanceAiSchedulerCrew().crew().kickoff(inputs=inputs)


def train():
    """
    Train the crew for a given number of iterations.
    """
    inputs = {
        'student_name': 'sample_value',
        'pdf_planning_path': 'sample_value',
        'csv_planning_path': 'sample_value',
        'json_task_path': 'sample_value',
        'new_task_description': 'sample_value',
        'module_name': 'sample_value',
        'task_deadline': 'sample_value'
    }
    try:
        StudentLifeBalanceAiSchedulerCrew().crew().train(n_iterations=int(sys.argv[1]), filename=sys.argv[2], inputs=inputs)

    except Exception as e:
        raise Exception(f"An error occurred while training the crew: {e}")

def replay():
    """
    Replay the crew execution from a specific task.
    """
    try:
        StudentLifeBalanceAiSchedulerCrew().crew().replay(task_id=sys.argv[1])

    except Exception as e:
        raise Exception(f"An error occurred while replaying the crew: {e}")

def test():
    """
    Test the crew execution and returns the results.
    """
    inputs = {
        'student_name': 'sample_value',
        'pdf_planning_path': 'sample_value',
        'csv_planning_path': 'sample_value',
        'json_task_path': 'sample_value',
        'new_task_description': 'sample_value',
        'module_name': 'sample_value',
        'task_deadline': 'sample_value'
    }
    try:
        StudentLifeBalanceAiSchedulerCrew().crew().test(n_iterations=int(sys.argv[1]), openai_model_name=sys.argv[2], inputs=inputs)

    except Exception as e:
        raise Exception(f"An error occurred while testing the crew: {e}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: main.py <command> [<args>]")
        sys.exit(1)

    command = sys.argv[1]
    if command == "run":
        run()
    elif command == "train":
        train()
    elif command == "replay":
        replay()
    elif command == "test":
        test()
    else:
        print(f"Unknown command: {command}")
        sys.exit(1)
