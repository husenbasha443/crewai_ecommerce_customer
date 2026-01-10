# src/ecommerce_support_crewai/main.py

from ecommerce_support_crewai.crew import EcommerceSupportCrewai

def run_crew(order_id: str):
    inputs = {
        "order_id": order_id
    }
    result = EcommerceSupportCrewai().crew().kickoff(inputs=inputs)
    return result
