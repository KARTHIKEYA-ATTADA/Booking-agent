"""
Booking Agent - AutoGen Multi-Agent System
Version: 1.0.0
Author: Karthikeya Attada

An intelligent booking agent for automated carrier booking management.
"""

__version__ = "1.0.0"
__author__ = "Karthikeya Attada"
__email__ = "attada.karthikeya@example.com"

from .booking_agent import BookingAgent
from .data_handlers import BookingDataHandler, BookingOrchestrator
from .mock_api import MockCarrierAPI
from .utils import (
    generate_booking_reference,
    load_json_file,
    save_json_file,
    validate_carrier_selection,
    create_booking_output
)

__all__ = [
    'BookingAgent',
    'BookingDataHandler',
    'BookingOrchestrator',
    'MockCarrierAPI',
    'generate_booking_reference',
    'load_json_file',
    'save_json_file',
    'validate_carrier_selection',
    'create_booking_output'
]
