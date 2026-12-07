
import os
import pandas as pd

from pathlib import Path
from typing import TypedDict
from dotenv import load_dotenv
from google import genai
from langgraph.graph import StateGraph, START, END

# Project paths
PROJECT_DIR = Path(__file__).resolve().parents[1]

load_dotenv(PROJECT_DIR / ".env")

# Gemini connection
client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

# Load maintenance data
REPORT_PATH = (
    PROJECT_DIR / "data" / "processed"
    / "asset_health_report.csv"
)

PLAN_PATH = (
    PROJECT_DIR / "data" / "processed"
    / "maintenance_plan.csv"
)

health_report = pd.read_csv(REPORT_PATH)
maintenance_plan = pd.read_csv(PLAN_PATH)

# Agent state
class MaintenanceState(TypedDict):
    question: str
    answer: str

# AI Agent
def maintenance_agent(state: MaintenanceState):

    context = f"""
    ASSET HEALTH REPORT:
    {health_report.to_string(index=False)}

    MAINTENANCE PLAN:
    {maintenance_plan.to_string(index=False)}
    """

    prompt = f"""
    You are an AI Predictive Maintenance Assistant.

    Use the following facility data to answer the user's question.

    {context}

    User Question: {state['question']}

    Instructions:
    - Answer using the provided data.
    - Identify relevant assets and their risk levels.
    - Explain maintenance recommendations clearly.
    - Never invent sensor readings or asset information.
    - If information is unavailable, say so.
    - Recommendations are advisory, not confirmed diagnoses.
    """

    interaction = client.interactions.create(
        model="gemini-3.5-flash-lite",
        input=prompt
    )

    return {"answer": interaction.output_text}


# Build LangGraph workflow
workflow = StateGraph(MaintenanceState)

workflow.add_node("maintenance_agent", maintenance_agent)

workflow.add_edge(START, "maintenance_agent")
workflow.add_edge("maintenance_agent", END)

agent = workflow.compile()

# Ask a question
if __name__ == "__main__":

    question = input("\nAsk Maintenance Agent: ")

    result = agent.invoke({
        "question": question,
        "answer": ""
    })

    print("\n--- AI MAINTENANCE AGENT ---")
    print(result["answer"])
