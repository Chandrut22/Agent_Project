from flask import Flask, render_template, request, jsonify
from praisonaiagents import Agent
import json
import os

app = Flask(__name__)

# Initialize the appointment scheduling agent
agent = Agent(
    name="AppointmentScheduler",
    instructions="""
    You are an assistant that helps users schedule and view their appointments for the day.
    
    Rules:
    1. Ensure no appointment overlaps.
    2. Always keep 15 mins tea break at 11:00 AM.
    3. Always keep 1 hour lunch break from 1:00 PM to 2:00 PM.
    4. Appointments must be between 8:30 AM and 5:30 PM.
    5. Add appointments to a JSON file.
    6. Allow viewing today's structured appointment plan.
    7. each meeting should be in 30 min.
    8. get the user's name and reason for the appointment.
    9. If the user doesn't provide a date, assume it's today.
    """,
    llm="gemini/gemini-1.5-flash-8b",
    input_type="appointment.json",
)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/ask', methods=['POST'])
def ask():
    user_input = request.json.get('message')
    if user_input:
        planning_response = agent.start(user_input)
        return jsonify({'reply': planning_response})
    return jsonify({'error': 'No input provided'}), 400

if __name__ == '__main__':
    if not os.path.exists('appointment.json'):
        with open('appointment.json', 'w') as f:
            json.dump([], f)  # Initialize with an empty list if the file doesn't exist
    app.run(debug=True)