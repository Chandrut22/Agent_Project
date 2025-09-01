from praisonaiagents import Agent
from booking_system import AppointmentSystem
import re
from datetime import datetime

class PraisonBookingAgent:
    def __init__(self):
        self.agent = Agent(instructions="You are a booking assistant. Collect name, date, time, and reason for appointments. Parse dates like '14.04.25', '15.4.25', '14-04-2025'; times like '9:30 AM', '14:30'; names as words; and reasons as phrases. Prompt for missing fields, check availability, and confirm or suggest alternatives. Break times: Tea (10:30-11:00 AM, 3:30-4:00 PM), Lunch (1:00-2:00 PM).")
        self.booking_system = AppointmentSystem()
        self.pending_booking = {}  # Store partial booking info

    def process_input(self, user_input):
        user_input = user_input.strip()
        if not user_input:
            return "Please provide some input."

        if "book" in user_input.lower():
            self.pending_booking = {}  # Start a new booking
            return self.handle_input(user_input)
        elif "view" in user_input.lower() or "list" in user_input.lower():
            return self.booking_system.view_appointments()
        elif self.pending_booking:
            return self.handle_input(user_input)
        else:
            return "Please say something like 'I need to book an appointment' or 'view appointments'."

    def handle_input(self, user_input):
        parts = [part.strip() for part in user_input.split(",") if part.strip()]
        used_parts = set()  # Track which parts are consumed

        date = None
        date_formats = [
            (r"(\d{1,2}[.-]\d{1,2}[.-]\d{4})", "%d.%m.%Y"),  # DD.MM.YYYY or D.M.YYYY
            (r"(\d{1,2}[.-]\d{1,2}[.-]\d{2})", "%d.%m.%y"),  # DD.MM.YY or D.M.YY
        ]
        for i, part in enumerate(parts):
            if i in used_parts:
                continue
            for regex, fmt in date_formats:
                match = re.match(regex, part)
                if match:
                    date_str = match.group(1).replace("-", ".")
                    # Pad single-digit day/month
                    d_parts = date_str.split(".")
                    if len(d_parts[0]) == 1:
                        d_parts[0] = f"0{d_parts[0]}"
                    if len(d_parts[1]) == 1:
                        d_parts[1] = f"0{d_parts[1]}"
                    date_str = ".".join(d_parts)
                    try:
                        date_obj = datetime.strptime(date_str, fmt)
                        date = date_obj.strftime("%Y-%m-%d")
                        self.pending_booking["date"] = date
                        used_parts.add(i)
                        break
                    except ValueError:
                        continue
            if date:
                break

        # Parse time
        time = None
        time_regex = r"(\d{1,2}:\d{2}\s*(AM|PM)?)"
        for i, part in enumerate(parts):
            if i in used_parts:
                continue
            match = re.match(time_regex, part, re.IGNORECASE)
            if match:
                time_str = match.group(1).strip()
                am_pm = match.group(2).upper() if match.group(2) else ""
                try:
                    if am_pm:
                        time_obj = datetime.strptime(time_str, "%I:%M %p")
                    else:
                        time_obj = datetime.strptime(time_str, "%H:%M")
                    time = time_obj.strftime("%H:%M")
                    self.pending_booking["time"] = time
                    used_parts.add(i)
                    break
                except ValueError:
                    continue

        # Parse name (look for words not used as date or time)
        name = None
        name_regex = r"([\w\s]+)"
        for i, part in enumerate(parts):
            if i in used_parts:
                continue
            match = re.match(name_regex, part)
            if match and not re.match(time_regex, part, re.IGNORECASE) and not any(re.match(regex, part) for regex, _ in date_formats):
                name = match.group(1).strip()
                # Avoid capturing reason-like words as name
                if name.lower() not in ("consultation", "meeting", "checkup", "follow-up", "discussion"):
                    self.pending_booking["name"] = name
                    used_parts.add(i)
                    break

        # Parse reason (last unused part or explicit keywords)
        reason = None
        for i, part in enumerate(parts):
            if i in used_parts:
                continue
            match = re.match(r"(\w[\w\s]+)", part)
            if match:
                reason = match.group(1).strip().capitalize()
                self.pending_booking["reason"] = reason
                used_parts.add(i)
                break

        # Check for all required fields
        required_fields = ["name", "date", "time", "reason"]
        missing_fields = [field for field in required_fields if not self.pending_booking.get(field)]

        if not missing_fields:
            return self.check_availability()
        return f"Please provide your {', '.join(missing_fields)}."

    def check_availability(self):
        date = self.pending_booking["date"]
        time = self.pending_booking["time"]
        name = self.pending_booking["name"]
        reason = self.pending_booking["reason"]

        print(f"Checking availability for {date} at {time}...")
        success, message = self.booking_system.book_appointment(name, date, time, reason)
        if success:
            self.pending_booking = {}  # Clear pending booking
        return message