import json
from unittest.mock import patch, MagicMock
from support_system.crew import run_ticket_processing

def main():
    # Load sample tickets
    with open('support_system/data/tickets.json', 'r') as f:
        tickets = json.load(f)

    # Mock values for the crew kickoffs
    mock_responses = [
        "Customer cannot access account due to 500 error.", # Summary TKT-001
        "Critical", # Urgency TKT-001
        "Dear Alice, we are fixing the 500 error.", # Draft TKT-001
        "Customer is questioning a $29.99 charge.", # Summary TKT-002
        "Medium", # Urgency TKT-002
        "Hello Bob, the charge is for Pro plan.", # Draft TKT-002
        "Customer requested a dark mode feature.", # Summary TKT-003
        "Low", # Urgency TKT-003
        "Hi Charlie, we've added dark mode to our list." # Draft TKT-003
    ]

    results = []
    print(f"Verifying system with {len(tickets)} tickets using unittest.mock...")

    # We mock the Crew.kickoff method to return our predefined responses
    with patch('crewai.Crew.kickoff') as mock_kickoff:
        mock_kickoff.side_effect = mock_responses

        for ticket in tickets:
            print(f"--- Verifying Ticket: {ticket['id']} ---")
            try:
                # We pass None for LLM since kickoff is mocked anyway
                result = run_ticket_processing(ticket, llm=None)
                results.append(result)
                print(f"Result for {ticket['id']}:")
                print(f"  Summary: {result['summary']}")
                print(f"  Urgency: {result['urgency']}")
            except Exception as e:
                print(f"Error during verification of ticket {ticket['id']}: {e}")

    # Save verification results
    with open('support_system/data/verification_results.json', 'w') as f:
        json.dump(results, f, indent=4)

    print("\nVerification complete. Results saved to support_system/data/verification_results.json")

if __name__ == "__main__":
    main()
