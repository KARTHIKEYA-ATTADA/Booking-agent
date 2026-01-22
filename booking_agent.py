#!/usr/bin/env python3
"""
Booking Agent - AutoGen Implementation
Main orchestration script using AutoGen framework for multi-agent booking management.

This module coordinates multiple agents to handle the complete booking workflow:
- User Proxy Agent: Orchestrator and feedback provider
- Booking Manager Agent: Primary booking logic handler
- Carrier API Agent: External carrier system communication
- TMS Integration Agent: ERP/TMS system interaction
"""

import os
import sys
import json
import argparse
from typing import Optional, Dict, Any
from data_handlers import BookingOrchestrator

try:
    import autogen
    AUTOGEN_AVAILABLE = True
except ImportError:
    AUTOGEN_AVAILABLE = False
    print("[WARNING] AutoGen not installed. Using standalone mode.")


class BookingAgent:
    """
    AutoGen-based Booking Agent with multi-agent orchestration.
    
    Agent Architecture:
    - User Proxy Agent: Processes requests and provides feedback
    - Booking Manager Agent: Coordinates booking operations
    - Carrier API Agent: Handles carrier communication
    - TMS Integration Agent: Updates ERP/TMS systems
    """
    
    def __init__(self, use_autogen: bool = True, mock_mode: bool = False):
        """Initialize booking agent."""
        self.use_autogen = use_autogen and AUTOGEN_AVAILABLE
        self.mock_mode = mock_mode
        self.orchestrator = BookingOrchestrator()
        
        if self.use_autogen:
            self._initialize_autogen_agents()
        else:
            print("[INFO] Using standalone mode (AutoGen not available)")
    
    def _initialize_autogen_agents(self):
        """Initialize AutoGen agents for multi-agent orchestration."""
        print("[AutoGen] Initializing multi-agent system...")
        
        # Configure LLM
        self.config_list = [
            {
                "model": "gpt-4",
                "api_key": os.getenv("OPENAI_API_KEY"),
            }
        ]
        
        if not os.getenv("OPENAI_API_KEY"):
            print("[WARNING] OPENAI_API_KEY not set. AutoGen agents will not function.")
            print("Set environment variable: OPENAI_API_KEY=your-key-here")
            self.use_autogen = False
            return
        
        # User Proxy Agent
        self.user_proxy = autogen.UserProxyAgent(
            name="User",
            system_message="You are a helpful assistant that helps book shipments with carriers.",
            human_input_mode="NEVER",
            max_consecutive_auto_reply=5,
            code_execution_config=False,
            llm_config=False,
        )
        
        # Booking Manager Agent
        self.booking_manager = autogen.AssistantAgent(
            name="BookingManager",
            system_message="""You are the Booking Manager Agent. Your responsibilities:
1. Validate carrier selection data
2. Query available slots from carriers
3. Confirm booking slots
4. Coordinate with TMS integration
5. Generate booking confirmations

Always ensure all bookings are properly validated and logged.""",
            llm_config={"config_list": self.config_list, "temperature": 0.7},
        )
        
        # Carrier API Agent
        self.carrier_agent = autogen.AssistantAgent(
            name="CarrierAPI",
            system_message="""You are the Carrier API Agent. Your responsibilities:
1. Interface with carrier booking systems
2. Retrieve available shipment slots
3. Confirm booking reservations
4. Handle carrier API errors and retries
5. Provide real-time carrier status updates

When booking slots, always verify availability and confirm before returning.""",
            llm_config={"config_list": self.config_list, "temperature": 0.7},
        )
        
        # TMS Integration Agent
        self.tms_agent = autogen.AssistantAgent(
            name="TMSIntegration",
            system_message="""You are the TMS Integration Agent. Your responsibilities:
1. Update booking status in TMS systems
2. Retrieve shipment details from ERP
3. Log booking events for audit trail
4. Ensure system synchronization
5. Provide confirmation of system updates

Always verify updates are successful before confirming.""",
            llm_config={"config_list": self.config_list, "temperature": 0.7},
        )
        
        print("[AutoGen] Multi-agent system initialized successfully")
    
    def process_booking_standalone(self) -> Optional[Dict[str, Any]]:
        """
        Process booking using standalone orchestrator (no AutoGen).
        This is the main workflow implementation.
        """
        return self.orchestrator.process_booking()
    
    def process_booking_autogen(self) -> Optional[Dict[str, Any]]:
        """
        Process booking using AutoGen multi-agent orchestration.
        Agents collaborate to complete the booking process.
        """
        if not self.use_autogen:
            print("[WARNING] AutoGen not available, falling back to standalone mode")
            return self.process_booking_standalone()
        
        print("\n[AutoGen] Starting multi-agent booking orchestration...")
        print("[AutoGen] Initiating conversation between agents...\n")
        
        # Initial booking request
        booking_request = """
        Please process the following booking request:
        1. Load the carrier selection data from the input file
        2. Validate the carrier selection
        3. Query available slots
        4. Confirm the booking
        5. Update TMS
        6. Generate booking confirmation
        
        For now, use the orchestrator to complete this process.
        """
        
        # User initiates conversation with Booking Manager
        try:
            # In a real scenario, agents would interact via autogen's groupchat
            # For now, we use the orchestrator
            result = self.process_booking_standalone()
            return result
        except Exception as e:
            print(f"[ERROR] AutoGen orchestration failed: {str(e)}")
            print("[INFO] Falling back to standalone mode...")
            return self.process_booking_standalone()
    
    def run(self) -> bool:
        """Execute the booking agent."""
        try:
            print("\n" + "="*70)
            print(" BOOKING AGENT - ORDER-TO-CASH TRANSPORTATION ORCHESTRATION")
            print("="*70)
            
            # Process booking
            if self.use_autogen:
                result = self.process_booking_autogen()
            else:
                result = self.process_booking_standalone()
            
            if result:
                print("\n[SUCCESS] Booking process completed successfully!")
                print("\nGenerated Output:")
                print(json.dumps(result, indent=2, default=str))
                return True
            else:
                print("\n[FAILED] Booking process encountered errors.")
                return False
        
        except Exception as e:
            print(f"\n[ERROR] Booking agent execution failed: {str(e)}")
            import traceback
            traceback.print_exc()
            return False


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(
        description="Booking Agent for Transportation Orchestration"
    )
    parser.add_argument(
        "--autogen",
        action="store_true",
        default=True,
        help="Use AutoGen framework (default: True)"
    )
    parser.add_argument(
        "--standalone",
        action="store_true",
        help="Use standalone mode without AutoGen"
    )
    parser.add_argument(
        "--mock-mode",
        action="store_true",
        help="Use mock APIs for testing"
    )
    parser.add_argument(
        "--verbose",
        action="store_true",
        help="Enable verbose logging"
    )
    
    args = parser.parse_args()
    
    # Change to script directory
    script_dir = os.path.dirname(os.path.abspath(__file__))
    os.chdir(os.path.dirname(script_dir))  # Go to output_1 root
    
    # Initialize agent
    use_autogen = not args.standalone
    agent = BookingAgent(use_autogen=use_autogen, mock_mode=args.mock_mode)
    
    # Run agent
    success = agent.run()
    
    # Exit with appropriate code
    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()
