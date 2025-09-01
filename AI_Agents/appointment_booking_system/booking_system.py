import json
from datetime import datetime, timedelta

class AppointmentSystem:
    def __init__(self, db_file="appointments.json"):
        self.db_file = db_file
        self.tea_break_1 = ("10:30", "11:00")  # Morning tea break
        self.tea_break_2 = ("15:30", "16:00")  # Afternoon tea break
        self.lunch_break = ("13:00", "14:00")  # Lunch break
        self.load_db()

    def load_db(self):
        try:
            with open(self.db_file, 'r') as f:
                self.data = json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            self.data = {"appointments": []}
            self.save_db()

    def save_db(self):
        with open(self.db_file, 'w') as f:
            json.dump(self.data, f, indent=2)

    def is_break_time(self, time):
        time_obj = datetime.strptime(time, "%H:%M")
        def is_within_break(start, end):
            start_time = datetime.strptime(start, "%H:%M")
            end_time = datetime.strptime(end, "%H:%M")
            return start_time <= time_obj < end_time

        return (is_within_break(self.tea_break_1[0], self.tea_break_1[1]) or
                is_within_break(self.tea_break_2[0], self.tea_break_2[1]) or
                is_within_break(self.lunch_break[0], self.lunch_break[1]))

    def book_appointment(self, name, date, time, reason):
        if self.is_break_time(time):
            return False, f"Cannot book during break times (Tea: 10:30-11:00 AM, 3:30-4:00 PM; Lunch: 1:00-2:00 PM). Please choose another time."

        for appt in self.data["appointments"]:
            if appt["date"] == date and appt["time"] == time:
                alternatives = self.get_alternative_slots(date)
                return False, f"That slot is already booked. Available slots for {date} are: {', '.join(alternatives) if alternatives else 'None'}."

        new_id = max([appt["id"] for appt in self.data["appointments"]], default=0) + 1
        appointment = {
            "id": new_id,
            "name": name,
            "date": date,
            "time": time,
            "reason": reason
        }
        self.data["appointments"].append(appointment)
        self.save_db()
        return True, f"Your appointment is confirmed for {name} on {date} at {time} for {reason}."

    def get_alternative_slots(self, date):
        possible_slots = []
        current_time = datetime.strptime("09:00", "%H:%M")
        end_time = datetime.strptime("17:00", "%H:%M")
        while current_time <= end_time:
            slot_time = current_time.strftime("%H:%M")
            if not self.is_break_time(slot_time):
                possible_slots.append(slot_time)
            current_time += timedelta(minutes=30)

        booked_slots = [appt["time"] for appt in self.data["appointments"] if appt["date"] == date]
        available_slots = [slot for slot in possible_slots if slot not in booked_slots]
        return available_slots[:3]

    def view_appointments(self):
        if not self.data["appointments"]:
            return "No appointments found."
        result = "Appointments:\n"
        for appt in self.data["appointments"]:
            result += f"ID: {appt['id']}, Name: {appt['name']}, Date: {appt['date']}, Time: {appt['time']}, Reason: {appt['reason']}\n"
        return result