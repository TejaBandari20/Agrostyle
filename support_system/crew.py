from crewai import Crew, Process
from .agents import create_summarizer_agent, create_urgency_classifier_agent, create_response_drafter_agent
from .tasks import create_summarize_task, create_classify_urgency_task, create_draft_response_task

def run_ticket_processing(ticket, llm=None):
    # Agents
    summarizer = create_summarizer_agent(llm)
    classifier = create_urgency_classifier_agent(llm)
    drafter = create_response_drafter_agent(llm)

    # Content for the tasks
    content = ticket['content']
    customer = ticket['customer']

    # Step 1: Summarize
    sum_task = create_summarize_task(summarizer, content)
    summary_crew = Crew(agents=[summarizer], tasks=[sum_task], process=Process.sequential)
    summary_result = summary_crew.kickoff()

    # Step 2: Classify Urgency
    urgency_task = create_classify_urgency_task(classifier, content)
    urgency_crew = Crew(agents=[classifier], tasks=[urgency_task], process=Process.sequential)
    urgency_result = urgency_crew.kickoff()

    # Step 3: Draft Response
    draft_task = create_draft_response_task(drafter, summary_result, urgency_result, customer)
    draft_crew = Crew(agents=[drafter], tasks=[draft_task], process=Process.sequential)
    draft_result = draft_crew.kickoff()

    return {
        "id": ticket['id'],
        "summary": str(summary_result),
        "urgency": str(urgency_result),
        "draft": str(draft_result)
    }
