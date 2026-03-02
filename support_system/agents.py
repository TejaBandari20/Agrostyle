from crewai import Agent

def create_summarizer_agent(llm=None):
    return Agent(
        role='Support Ticket Summarizer',
        goal='Create a concise summary of the customer support ticket, capturing the core issue and any critical details.',
        backstory='You are an expert at distilling complex customer issues into clear, actionable summaries. Your goal is to help support teams understand the problem at a glance.',
        verbose=True,
        allow_delegation=False,
        llm=llm
    )

def create_urgency_classifier_agent(llm=None):
    return Agent(
        role='Urgency Classifier',
        goal='Classify the urgency of the support ticket as Low, Medium, High, or Critical based on the content and potential business impact.',
        backstory='You have a keen eye for identifying the severity of customer issues. You understand the difference between a minor feature request and a major system outage.',
        verbose=True,
        allow_delegation=False,
        llm=llm
    )

def create_response_drafter_agent(llm=None):
    return Agent(
        role='Support Response Drafter',
        goal='Draft a professional and helpful response to the customer based on the issue summary and its urgency.',
        backstory='You are known for your empathetic and professional communication. You can handle everything from apologetic technical support to polite billing clarifications.',
        verbose=True,
        allow_delegation=False,
        llm=llm
    )
