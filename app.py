from flask import Flask, request, jsonify
from flask_cors import CORS  # Import CORS
from datetime import datetime

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes


# In-memory storage for parking slots (replace with a database later)
parking_slots = {}

def is_time_available(start_time, end_time):
    for slot in parking_slots.values():
        if not (end_time <= slot['start_time'] or start_time >= slot['end_time']):
            return False
    return True

@app.route('/book-slot', methods=['POST'])
def book_slot():
    data = request.get_json()  # Get JSON data
    name = data.get('name')
    vehicle_type = data.get('vehicle-type')
    plate_number = data.get('plate-number')
    start_time_str = data.get('start-time')
    end_time_str = data.get('end-time')
    
    # Simple validation
    if not all([name, vehicle_type, plate_number, start_time_str, end_time_str]):
        return jsonify({'error': 'Missing required fields'}), 400

    try:
        # Parse the ISO format directly using fromisoformat
        start_time = datetime.fromisoformat(start_time_str)
        end_time = datetime.fromisoformat(end_time_str)
    except ValueError:
        return jsonify({'error': 'Invalid date format, use YYYY-MM-DDTHH:MM'}), 400

    # Check if the requested time is available
    if not is_time_available(start_time, end_time):
        return jsonify({'error': 'Requested time slot is not available'}), 400

    # Book the parking slot
    parking_slot_id = len(parking_slots) + 1
    parking_slots[parking_slot_id] = {
        'name': name,
        'vehicle_type': vehicle_type,
        'plate_number': plate_number,
        'start_time': start_time.isoformat(),  # Store as ISO format string
        'end_time': end_time.isoformat()       # Store as ISO format string
    }

    return jsonify({'message': 'Parking slot booked successfully', 'slot_id': parking_slot_id}), 201

if __name__ == '__main__':
    app.run(debug=True)
