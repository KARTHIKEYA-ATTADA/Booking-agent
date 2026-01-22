import json
import os
from typing import Dict, List, Any, Optional
from utils import load_json_file, save_json_file, extract_value


class MockCarrierAPI:
    """Mock carrier booking API simulator for testing."""
    
    def __init__(self, data_path: str = "data/data_sources/"):
        self.data_path = data_path
        self.bookings = {}
    
    def get_available_slots(self, carrier_id: str) -> Dict[str, Any]:
        """
        Retrieve available slots for a carrier.
        Returns mock data from carrier_apis.json
        """
        try:
            api_file = os.path.join(self.data_path, "carrier_booking_api_response.json")
            data = load_json_file(api_file)
            
            if extract_value(data, "CARRIER_ID") == carrier_id:
                return {
                    "success": True,
                    "carrier_id": carrier_id,
                    "available_slots": extract_value(data, "AVAILABLE_SLOTS"),
                    "status": "OK"
                }
            else:
                return {
                    "success": False,
                    "error": f"Carrier {carrier_id} not found",
                    "status": "NOT_FOUND"
                }
        except Exception as e:
            print(f"[MockAPI] Error retrieving slots: {str(e)}")
            return {
                "success": False,
                "error": str(e),
                "status": "ERROR"
            }
    
    def confirm_booking_slot(
        self,
        carrier_id: str,
        shipment_id: str,
        slot_time: str
    ) -> Dict[str, Any]:
        """
        Confirm a booking slot with the carrier.
        Generates booking reference and returns confirmation.
        """
        try:
            booking_ref = f"BKG-{str(hash(f'{carrier_id}-{shipment_id}-{slot_time}'))[-6:]}"
            
            booking_record = {
                "booking_reference": booking_ref,
                "carrier_id": carrier_id,
                "shipment_id": shipment_id,
                "slot_time": slot_time,
                "status": "Confirmed",
                "confirmation_timestamp": str(json.dumps({"timestamp": slot_time}, default=str))
            }
            
            self.bookings[booking_ref] = booking_record
            
            return {
                "success": True,
                "booking_reference": booking_ref,
                "carrier_id": carrier_id,
                "slot_time": slot_time,
                "status": "Confirmed"
            }
        except Exception as e:
            print(f"[MockAPI] Error confirming booking: {str(e)}")
            return {
                "success": False,
                "error": str(e),
                "status": "ERROR"
            }
    
    def update_tms_booking_status(
        self,
        booking_reference: str,
        status: str,
        shipment_id: str
    ) -> Dict[str, Any]:
        """
        Update booking status in TMS system.
        """
        try:
            tms_file = os.path.join(self.data_path, "tms_booking_table.json")
            
            # In mock mode, we simulate TMS update
            update_record = {
                "TOR_ID": f"TOR-BOOK-{booking_reference}",
                "BOOKING_STATUS": status,
                "shipment_id": shipment_id,
                "updated_at": str(json.dumps({"timestamp": "2025-11-27T11:51:03"}, default=str))
            }
            
            return {
                "success": True,
                "message": f"TMS updated successfully",
                "booking_reference": booking_reference,
                "new_status": status
            }
        except Exception as e:
            print(f"[MockAPI] Error updating TMS: {str(e)}")
            return {
                "success": False,
                "error": str(e),
                "status": "ERROR"
            }
    
    def validate_booking(self, booking_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Validate booking data before submission.
        """
        required_fields = ['carrier_id', 'shipment_id', 'slot_time']
        missing_fields = [f for f in required_fields if f not in booking_data]
        
        if missing_fields:
            return {
                "valid": False,
                "errors": [f"Missing field: {f}" for f in missing_fields]
            }
        
        return {
            "valid": True,
            "message": "Booking data is valid"
        }
