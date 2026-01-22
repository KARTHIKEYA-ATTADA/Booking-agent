import json
import os
from typing import Dict, List, Any, Optional
from utils import (
    load_json_file, save_json_file, extract_value,
    validate_carrier_selection, generate_booking_reference,
    select_best_slot, create_booking_output, create_booking_log_entry,
    create_full_booking_log, format_timestamp
)
from mock_api import MockCarrierAPI


class BookingDataHandler:
    """Handles all data operations for the booking agent."""
    
    def __init__(self, base_path: str = "data"):
        self.base_path = base_path
        self.inputs_path = os.path.join(base_path, "inputs")
        self.outputs_path = os.path.join(base_path, "outputs")
        self.data_sources_path = os.path.join(base_path, "data_sources")
        
        # Create directories if they don't exist
        os.makedirs(self.inputs_path, exist_ok=True)
        os.makedirs(self.outputs_path, exist_ok=True)
        os.makedirs(self.data_sources_path, exist_ok=True)
    
    def load_carrier_selection(self) -> Optional[Dict[str, Any]]:
        """Load carrier selection data from input."""
        try:
            file_path = os.path.join(self.inputs_path, "carrier_selection.json")
            data = load_json_file(file_path)
            print("[DataHandler] Carrier selection loaded successfully")
            return data
        except FileNotFoundError:
            print(f"[DataHandler] Input file not found. Creating sample data...")
            return self._create_sample_carrier_selection()
        except Exception as e:
            print(f"[DataHandler] Error loading carrier selection: {str(e)}")
            return None
    
    def _create_sample_carrier_selection(self) -> Dict[str, Any]:
        """Create sample carrier selection data for demonstration."""
        sample_data = {
            "VBELN": {
                "value": "450987",
                "description": "Sales Document Number"
            },
            "shipment_id": {
                "value": "SHP-20251127-001",
                "description": "Internal Shipment Identifier"
            },
            "selected_carrier": {
                "value": "CAR-DELTA",
                "description": "Chosen Carrier"
            },
            "carrier_rating": {
                "value": 4.7,
                "description": "Carrier Performance Rating"
            },
            "cost_estimate": {
                "value": 1200.5,
                "description": "Estimated Freight Cost"
            },
            "service_level": {
                "value": "Express",
                "description": "Service Level Selected"
            },
            "validation_status": {
                "value": "Passed",
                "description": "Validation Check Status"
            },
            "timestamp": {
                "value": format_timestamp(),
                "description": "Processing Timestamp"
            }
        }
        
        # Save sample data
        file_path = os.path.join(self.inputs_path, "carrier_selection.json")
        save_json_file(file_path, sample_data)
        print(f"[DataHandler] Sample data created at {file_path}")
        return sample_data
    
    def save_booking_output(self, booking_data: Dict[str, Any]) -> bool:
        """Save booking confirmation output."""
        try:
            file_path = os.path.join(self.outputs_path, "booking_output.json")
            save_json_file(file_path, booking_data)
            print(f"[DataHandler] Booking output saved to {file_path}")
            return True
        except Exception as e:
            print(f"[DataHandler] Error saving booking output: {str(e)}")
            return False
    
    def save_booking_log(self, log_data: Dict[str, Any]) -> bool:
        """Save booking activity log."""
        try:
            file_path = os.path.join(self.outputs_path, "booking_log.json")
            save_json_file(file_path, log_data)
            print(f"[DataHandler] Booking log saved to {file_path}")
            return True
        except Exception as e:
            print(f"[DataHandler] Error saving booking log: {str(e)}")
            return False
    
    def load_data_source(self, filename: str) -> Optional[Dict[str, Any]]:
        """Load data source file."""
        try:
            file_path = os.path.join(self.data_sources_path, filename)
            return load_json_file(file_path)
        except Exception as e:
            print(f"[DataHandler] Error loading data source {filename}: {str(e)}")
            return None


class BookingOrchestrator:
    """Main booking orchestration logic."""
    
    def __init__(self):
        self.data_handler = BookingDataHandler()
        self.api = MockCarrierAPI(self.data_handler.data_sources_path)
        self.booking_logs = []
    
    def add_log_entry(self, event_type: str, details: str, booking_ref: Optional[str] = None):
        """Add entry to booking log."""
        entry = create_booking_log_entry(event_type, details, booking_ref)
        self.booking_logs.append(entry)
        print(f"[Log] {event_type}: {details}")
    
    def process_booking(self) -> Optional[Dict[str, Any]]:
        """
        Main booking process orchestration.
        
        Steps:
        1. Load carrier selection data
        2. Validate carrier selection
        3. Query available slots
        4. Select optimal slot
        5. Confirm booking with carrier
        6. Update TMS
        7. Generate booking confirmation
        """
        
        print("\n" + "="*60)
        print("BOOKING AGENT - ORCHESTRATION START")
        print("="*60)
        
        # Step 1: Load carrier selection
        print("\n[Step 1] Loading carrier selection data...")
        carrier_data = self.data_handler.load_carrier_selection()
        if not carrier_data:
            self.add_log_entry("ERROR", "Failed to load carrier selection data")
            return None
        self.add_log_entry("CARRIER_SELECTION_LOADED", "Carrier selection data retrieved successfully")
        
        # Step 2: Validate carrier selection
        print("\n[Step 2] Validating carrier selection...")
        if not validate_carrier_selection(carrier_data):
            self.add_log_entry("VALIDATION_FAILED", "Carrier selection validation failed")
            return None
        self.add_log_entry("VALIDATION_PASSED", "Carrier selection validation successful")
        
        # Extract required fields
        carrier_id = extract_value(carrier_data, "selected_carrier")
        shipment_id = extract_value(carrier_data, "shipment_id")
        
        # Step 3: Query available slots
        print(f"\n[Step 3] Querying available slots for carrier {carrier_id}...")
        slots_response = self.api.get_available_slots(carrier_id)
        
        if not slots_response.get("success"):
            self.add_log_entry("SLOT_QUERY_FAILED", f"Failed to query slots: {slots_response.get('error')}")
            return None
        
        available_slots = slots_response.get("available_slots", [])
        self.add_log_entry(
            "SLOTS_RETRIEVED",
            f"Retrieved {len(available_slots)} available slots",
            None
        )
        print(f"  Available slots: {available_slots}")
        
        # Step 4: Select optimal slot
        print("\n[Step 4] Selecting optimal slot...")
        selected_slot = select_best_slot(available_slots)
        
        if not selected_slot:
            self.add_log_entry("SLOT_SELECTION_FAILED", "No suitable slot found")
            return None
        
        self.add_log_entry(
            "SLOT_SELECTED",
            f"Slot selected: {selected_slot}",
            None
        )
        print(f"  Selected slot: {selected_slot}")
        
        # Step 5: Confirm booking with carrier
        print("\n[Step 5] Confirming booking with carrier API...")
        booking_response = self.api.confirm_booking_slot(carrier_id, shipment_id, selected_slot)
        
        if not booking_response.get("success"):
            self.add_log_entry(
                "BOOKING_CONFIRMATION_FAILED",
                f"Failed to confirm booking: {booking_response.get('error')}"
            )
            return None
        
        booking_reference = booking_response.get("booking_reference")
        self.add_log_entry(
            "BOOKING_CONFIRMED",
            f"Booking confirmed with reference: {booking_reference}",
            booking_reference
        )
        print(f"  Booking reference: {booking_reference}")
        
        # Step 6: Update TMS
        print("\n[Step 6] Updating TMS booking status...")
        tms_response = self.api.update_tms_booking_status(booking_reference, "Confirmed", shipment_id)
        
        if not tms_response.get("success"):
            self.add_log_entry(
                "TMS_UPDATE_FAILED",
                f"Failed to update TMS: {tms_response.get('error')}",
                booking_reference
            )
            # Don't fail the entire process if TMS update fails
        else:
            self.add_log_entry(
                "TMS_UPDATED",
                "TMS booking status updated successfully",
                booking_reference
            )
        
        # Step 7: Generate booking confirmation
        print("\n[Step 7] Generating booking confirmation output...")
        booking_output = create_booking_output(
            carrier_data,
            booking_reference,
            selected_slot,
            "Confirmed"
        )
        
        # Save outputs
        print("\n[Step 8] Saving outputs...")
        self.data_handler.save_booking_output(booking_output)
        
        booking_log = create_full_booking_log(
            shipment_id,
            booking_reference,
            self.booking_logs
        )
        self.data_handler.save_booking_log(booking_log)
        
        self.add_log_entry("BOOKING_COMPLETED", "Booking process completed successfully", booking_reference)
        
        print("\n" + "="*60)
        print("BOOKING AGENT - ORCHESTRATION COMPLETED")
        print(f"Booking Reference: {booking_reference}")
        print(f"Status: SUCCESS")
        print("="*60 + "\n")
        
        return booking_output
