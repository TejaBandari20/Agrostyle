import json
import os
from support_system.crew import run_ticket_processing

def main():
    tickets_path = 'support_system/data/tickets.json'

    if not os.path.exists(tickets_path):
        print(f"Tickets file not found at {tickets_path}")
        return

    with open(tickets_path, 'r') as f:
        tickets = json.load(f)

    results = []
    print(f"Processing {len(tickets)} tickets...")

    for ticket in tickets:
        print(f"--- Processing Ticket: {ticket['id']} ---")
        try:
            # Note: This will fail without an API key unless we provide a mock LLM.
            # This is the standard entry point for production use.
            result = run_ticket_processing(ticket)
            results.append(result)
            print(f"Result for {ticket['id']}: Summary: {result['summary']}, Urgency: {result['urgency']}")
        except Exception as e:
            print(f"Error processing ticket {ticket['id']}: {e}")

    # Save results to a file
    with open('support_system/data/results.json', 'w') as f:
        json.dump(results, f, indent=4)

    print("\nProcessing complete. Results saved to support_system/data/results.json")

if __name__ == "__main__":
    main()
