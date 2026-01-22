import json
import os
import random
import string
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Any


def generate_booking_reference() -> str:
    """Generate a unique booking reference number."""
    timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
    random_suffix = ''.join(random.choices(string.digits, k=6))
    return f"BKG-{random_suffix}"


def load_json_file(file_path: str) -> Dict[str, Any]:
    """Load JSON file with error handling."""
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"File not found: {file_path}")
    
    with open(file_path, 'r') as f:
        return json.load(f)


def save_json_file(file_path: str, data: Dict[str, Any], indent: int = 4) -> None:
    """Save data to JSON file with error handling."""
    os.makedirs(os.path.dirname(file_path), exist_ok=True)
    with open(file_path, 'w') as f:
        json.dump(data, f, indent=indent, default=str)


def extract_value(data: Dict[str, Any], key: str) -> Any:
    """Extract value from nested dict structure."""
    if isinstance(data.get(key), dict):
        return data[key].get('value')
    return data.get(key)


def validate_carrier_selection(carrier_data: Dict[str, Any]) -> bool:
    """Validate carrier selection data has required fields."""
    required_fields = [
        'VBELN',
        'shipment_id',
        'selected_carrier',
        'service_level',
        'validation_status'
    ]
    
    for field in required_fields:
        if field not in carrier_data:
            print(f"[ERROR] Missing required field: {field}")
            return False
    
    validation_status = extract_value(carrier_data, 'validation_status')
    if validation_status != 'Passed':
        print(f"[ERROR] Validation status is not 'Passed': {validation_status}")
        return False
    
    return True


def select_best_slot(available_slots: List[str], preferences: Optional[Dict] = None) -> Optional[str]:
    """
    Select the best available slot based on preferences.
    Default: select the first available slot.
    """
    if not available_slots:
        return None
    
    # In a real scenario, this would implement complex logic based on:
    # - Delivery time windows
    # - Cost optimization
    # - Service level requirements
    # For now, select the first available slot
    return available_slots[0]


def format_timestamp() -> str:
    """Generate current timestamp in ISO format."""
    return datetime.utcnow().isoformat() + "Z"


def create_booking_output(
    carrier_data: Dict[str, Any],
    booking_reference: str,
    slot_time: str,
    status: str = "Confirmed"
) -> Dict[str, Any]:
    """Create booking output in the expected format."""
    return {
        "VBELN": {
            "value": extract_value(carrier_data, "VBELN"),
            "description": "Sales Document Number"
        },
        "shipment_id": {
            "value": extract_value(carrier_data, "shipment_id"),
            "description": "Internal Shipment Identifier"
        },
        "carrier_id": {
            "value": extract_value(carrier_data, "selected_carrier"),
            "description": "Carrier Identifier"
        },
        "booking_reference": {
            "value": booking_reference,
            "description": "Booking Reference Number"
        },
        "slot_time": {
            "value": slot_time,
            "description": "Confirmed Slot Time"
        },
        "status": {
            "value": status,
            "description": "Booking Status"
        },
        "timestamp": {
            "value": format_timestamp(),
            "description": "Processing Timestamp"
        }
    }


def create_booking_log_entry(
    event_type: str,
    details: str,
    booking_reference: Optional[str] = None
) -> Dict[str, Any]:
    """Create a single booking log entry."""
    return {
        "timestamp": format_timestamp(),
        "event_type": event_type,
        "details": details,
        "booking_reference": booking_reference
    }


def create_full_booking_log(
    shipment_id: str,
    booking_reference: str,
    events: List[Dict[str, Any]]
) -> Dict[str, Any]:
    """Create complete booking log structure."""
    return {
        "booking_id": booking_reference,
        "shipment_id": shipment_id,
        "created_at": format_timestamp(),
        "events": events
    }
