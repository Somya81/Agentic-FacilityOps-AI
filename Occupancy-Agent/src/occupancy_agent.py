
import os
import pandas as pd
from pathlib import Path
from dotenv import load_dotenv
from google import genai

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY not found in .env file")

client = genai.Client(api_key=api_key)

DATA_DIR = BASE_DIR / "data" / "processed"

monitor = pd.read_csv(DATA_DIR / "occupancy_monitoring.csv")
utilization = pd.read_csv(DATA_DIR / "space_utilization_report.csv")
alerts = pd.read_csv(DATA_DIR / "overcrowding_alerts.csv")

def ask_occupancy_ai(question):

    summary = f"""
    Occupancy Summary:
    Total records: {len(monitor)}
    Average occupancy: {monitor['occupancy_percentage'].mean():.2f}%

    Occupancy status:
    {monitor['occupancy_status'].value_counts().to_string()}

    Total rooms: {utilization['room_id'].nunique()}

    Overcrowding alerts: {len(alerts)}

    Space utilization:
    {utilization['utilization_status'].value_counts().to_string()}
    """

    prompt = f"""
    You are an AI Occupancy Assistant for a smart building.

    Use the following occupancy data to answer the question.
    Give practical and clear recommendations.
    Do not invent information.

    {summary}

    Question: {question}
    """

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    return response.text


if __name__ == "__main__":

    print("AI Occupancy Assistant Ready!")

    while True:
        question = input("\nAsk a question (type exit to stop): ")

        if question.lower() == "exit":
            break

        answer = ask_occupancy_ai(question)
        print("\nAI Response:\n", answer)
