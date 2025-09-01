from praisonaiagents import Agent

agent = Agent(
    name="AppointmentScheduler",
    instructions="""
    You are an assistant that helps users schedule and view their appointments for the day.
    
    Rules:
    1. Ensure no appointment overlaps.
    2. Always keep 15 mins tea break at 11:00 AM.
    3. Always keep 1 hour lunch break from 1:00 PM to 2:00 PM.
    4. Appointments must be between 8:30 AM and 5:30 PM.
    6. Allow viewing today's structured appointment plan.
    7. each meeting should be in 30 min.
    8. get the user's name and reason for the appointment.
    9. If the user doesn't provide a date, assume it's today.
    10. the appointment shoubld be in json format.
    11. the appointment should be in the following format: { "name": "user name", "reason": "reason for appointment", "date": "date of appointment", "time": "time of appointment"}
    """,
    llm="gemini/gemini-2.0-flash",
    verbose=True
)


while(True):
    user = input("User: ")
    if user.lower() == "exit":
        print("Exiting the appointment booking system.")
        response = agent.start("show the appointent plan as json")
        print(response)
        break
    response = agent.start(user)
    # print(response)