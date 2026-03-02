from crewai import Task

def create_summarize_task(agent, ticket_content):
    return Task(
        description=f"Analyze the following customer support ticket and create a one-sentence summary of the issue: {ticket_content}",
        expected_output="A single sentence that clearly summarizes the core problem or request.",
        agent=agent
    )

def create_classify_urgency_task(agent, ticket_content):
    return Task(
        description=f"Evaluate the urgency of this ticket based on its content: {ticket_content}. Use only 'Low', 'Medium', 'High', or 'Critical'.",
        expected_output="A single word representing the urgency level: 'Low', 'Medium', 'High', or 'Critical'.",
        agent=agent
    )

def create_draft_response_task(agent, summary, urgency, customer_name):
    return Task(
        description=f"Write a draft response to {customer_name}. The issue summary is: '{summary}'. The classified urgency level is '{urgency}'. Ensure the tone is appropriate for the urgency level.",
        expected_output="A professional email or message draft addressed to the customer.",
        agent=agent
    )
