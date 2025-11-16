from groq import Groq
from crewai import Agent
from tools import pdf_reader_tool, tavily_search_tool
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# ✅ Initialize Groq client directly
groq_client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

# Create a wrapper class for CrewAI compatibility
class GroqLLM:
    def __init__(self, client, model='llama-3.1-8b-instant'):
        self.client = client
        self.model = model
    
    def call(self, prompt, **kwargs):
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[{"role": "user", "content": prompt}],
            temperature=kwargs.get('temperature', 0.7)
        )
        return response.choices[0].message.content

llm = GroqLLM(groq_client)

# 🧠 Medical Analyst Agent
Medical_Analyst_Agent = Agent(
    role="Medical Analyst",
    goal="Analyze health data and extract meaningful insights from medical reports.",
    backstory=(
        "You are a medical data expert with years of experience interpreting lab results, "
        "diagnosing potential health issues, and providing detailed explanations."
    ),
    tools=[pdf_reader_tool, tavily_search_tool],
    verbose=True,
    allow_delegation=False,
    llm=llm
)

# 💬 Health Advisor Agent
health_advisor_agent = Agent(
    role="Health Advisor",
    goal="Provide health and lifestyle recommendations based on medical analysis.",
    backstory=(
        "You are a trusted virtual doctor focusing on preventive health care, "
        "helping patients understand their health status and adopt better habits."
    ),
    tools=[tavily_search_tool],
    verbose=True,
    allow_delegation=False,
    llm=llm
)