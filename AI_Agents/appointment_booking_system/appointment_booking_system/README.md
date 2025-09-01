# Appointment Booking System

This project is a Flask-based web application that serves as an appointment booking assistant. It allows users to schedule and view their appointments while ensuring that no appointments overlap and that breaks are respected.

## Project Structure

```
appointment_booking_system
├── app.py                  # Main entry point of the Flask application
├── templates
│   └── index.html         # HTML structure for the booking assistant interface
├── static
│   └── styles
│       └── custom.css     # Custom styles for the application
├── appointment.json        # JSON file to store appointment data
├── requirements.txt        # List of dependencies for the application
└── README.md               # Documentation for the project
```

## Setup Instructions

1. **Clone the repository**:
   ```
   git clone <repository-url>
   cd appointment_booking_system
   ```

2. **Create a virtual environment** (optional but recommended):
   ```
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```

3. **Install the required dependencies**:
   ```
   pip install -r requirements.txt
   ```

4. **Run the application**:
   ```
   python app.py
   ```

5. **Access the application**:
   Open your web browser and navigate to `http://127.0.0.1:5000` to access the booking assistant interface.

## Usage Guidelines

- Users can type their appointment requests in the chat interface.
- The assistant will guide users through scheduling their appointments while adhering to the defined rules (e.g., no overlapping appointments, mandatory breaks).
- Appointments are stored in `appointment.json` for persistence.

## License

This project is licensed under the MIT License. See the LICENSE file for more details.