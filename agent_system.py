import json
import re
import os
from dotenv import load_dotenv
from together import Together

# Load API key from .env file
load_dotenv()
TOGETHER_API_KEY = os.getenv("TOGETHER_API_KEY")

# Initialize Together AI client
client = Together(api_key=TOGETHER_API_KEY)

def get_flight_info(flight_number: str) -> dict:
    """
    Retrieves flight information from a simulated database.

    Parameters:
    flight_number (str): The flight number to look up.

    Returns:
    dict: A dictionary containing flight details such as departure time, destination, and status.
          Returns an empty dictionary if the flight number is not found.
    """
    flight_database = {
        "AI123": {"departure_time": "08:00 AM", "destination": "Delhi", "status": "Delayed"},
        "AI456": {"departure_time": "12:30 PM", "destination": "Mumbai", "status": "On Time"},
        "AI789": {"departure_time": "04:15 PM", "destination": "Bangalore", "status": "Cancelled"},
    }
    
    return {"flight_number": flight_number, **flight_database.get(flight_number, {})} if flight_number in flight_database else {}

def info_agent_request(flight_number: str) -> str:
    """
    Calls get_flight_info and returns flight details as a JSON string.

    Parameters:
    flight_number (str): The flight number to fetch details for.

    Returns:
    str: A JSON-formatted string containing flight information.
         Returns an empty JSON object `{}` if the flight is not found.
    """
    flight_info = get_flight_info(flight_number)
    return json.dumps(flight_info) if flight_info else json.dumps({})

def qa_agent_respond(user_query: str) -> str:
    """
    Processes the user's flight query, retrieves relevant flight details,
    and generates a structured AI-powered response.

    - Extracts flight number from user query using regex.
    - Calls info_agent_request to fetch flight data.
    - Generates a response prompt based on flight availability.
    - Uses Together AI (Llama 3) to formulate a concise reply.
    
    Parameters:
    user_query (str): The user's input query regarding flight information.

    Returns:
    str: A JSON-formatted string containing the AI-generated response.
    """
    # Extract flight number from the query
    match = re.search(r'Flight\s*(AI\d+)', user_query, re.IGNORECASE)
    
    if match:
        flight_number = match.group(1).upper()
        response = info_agent_request(flight_number)
        flight_data = json.loads(response)
        
        if flight_data:
            prompt = (f"The user asked: '{user_query}'. Based on the flight details, respond in a friendly manner: "
                      f"Flight {flight_data['flight_number']} departs at {flight_data['departure_time']} "
                      f"to {flight_data['destination']}. Current status: {flight_data['status']}.")
        else:
            prompt = f"The user asked: '{user_query}'. Respond with 'Flight {flight_number} not found in database.'"
    else:
        prompt = f"The user asked: '{user_query}'. Respond with 'Invalid query. Please specify a flight number.'"
    
    # Generate AI response using Together AI
    response = client.chat.completions.create(
        model="meta-llama/Llama-3.3-70B-Instruct-Turbo",
        messages=[
            {"role": "system", "content": "You are an AI assistant helping users with flight information. You answer in a concise manner with less words like formatted text and no extra commentary."},
            {"role": "user", "content": prompt}
        ]
    )
    
    # Extract and return the AI-generated answer in JSON format
    answer = response.choices[0].message.content.strip()
    return json.dumps({"answer": answer})

# Test Cases
if __name__ == "__main__":
    """
    Runs an interactive loop where users can input flight queries.
    The program responds with AI-generated flight details or an error message.
    """
    while True:
        user_query = input("Enter your flight query (or type 'exit' to quit): ")
        if user_query.lower() == "exit":
            print("Exiting the program. Goodbye!")
            break
        print(qa_agent_respond(user_query))  # Expected structured JSON for unknown flight
