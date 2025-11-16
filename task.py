from crewai import Task
from agents import Medical_Analyst_Agent, health_advisor_agent


analyze_medical_report_task = Task(
    description=(
        "Read and analyze the medical report PDF located at {pdf_path}. "
        "Extract important health metrics, test names, and any anomalies "
        "such as high cholesterol, elevated glucose, or low hemoglobin. "
        "Answer the user's specific question: {query}. "
        "Summarize findings clearly and in a structured format."
    ),
    expected_output=(
        "A comprehensive analysis containing:\n"
        "1. Extracted medical data and test results\n"
        "2. Detected anomalies or concerning values\n"
        "3. Direct answer to the user's question: {query}\n"
        "4. Summary in structured format"
    ),
    agent=Medical_Analyst_Agent,
)


health_advice_task = Task(
    description=(
        "Based on the medical analysis from the previous task, "
        "provide personalized health recommendations and lifestyle improvements. "
        "Address the user's concern: {query}. "
        "Provide evidence-based advice and suggest when to consult a specialist. "
        "Ensure all advice is medically responsible and actionable."
    ),
    expected_output=(
        "A personalized health advice report containing:\n"
        "1. Specific recommendations for any identified health issues\n"
        "2. Lifestyle and dietary suggestions\n"
        "3. When to seek professional medical consultation\n"
        "4. Clear action steps the user can take\n"
        "5. Direct response to: {query}"
    ),
    agent=health_advisor_agent,
    context=[analyze_medical_report_task]  # This task depends on the first task
)


__all__ = [
    "analyze_medical_report_task",
    "health_advice_task",
]