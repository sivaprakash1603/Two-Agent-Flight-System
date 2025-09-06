**Two-Agent Flight System:**

**Overview:**
This project implements a two-agent system where AI agents collaborate to answer user queries about airline flights. It uses the Together AI API with the Meta Llama 3.3 70B Instruct Turbo
model to process user queries and return structured JSON responses.

**Features:**
Info Agent: Fetches flight details based on flight numbers.
QA Agent: Processes user queries, retrieves relevant flight data, and returns structured responses.
Edge Case Handling: Manages missing flight numbers, empty queries, and unrecognized flights.
Structured JSON Output: Ensures consistent responses.

**Technologies Used:**
1.Python
2.Together AI API
3.Meta Llama 3.3 70B Instruct Turbo Model
4.dotenv (for API key management)

**Installation**

1. Navigate to project root folder(problem1)

2. Set Up Virtual Environment

python -m venv venv
source venv/bin/activate  # On Windows use: venv\Scripts\activate

3. Install Dependencies

pip install -r requirements.txt

4. Configure API Key

Create a .env file in the project directory and add your Together AI API Key:

TOGETHER_API_KEY=your_api_key_here

**Usage:**
Run the script to test flight queries:

python agent_system.py

**Example Queries & Responses:**
Valid Flight Query:
Input: "When does Flight AI123 depart?"
Output: {"answer": "Flight AI123 is headed to Delhi, departing at 08:00 AM, but it's currently delayed."}

Unknown Flight Query:
Input:"What is the status of Flight AI999?"
Output:{"answer": "Flight AI999 not found in database."}

Empty Query:
Input:" "
Output:{"answer": "Invalid query. Please enter a valid question."}
