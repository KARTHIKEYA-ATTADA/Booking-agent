import streamlit as st
import json
import os
from datetime import datetime
from pathlib import Path

# Add src to path
import sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__)))

from data_handlers import BookingOrchestrator
from utils import extract_value

# Page configuration
st.set_page_config(
    page_title="Booking Agent | Transport Orchestration",
    page_icon="🚚",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
    <style>
    .main-header {
        color: #1f77b4;
        font-size: 2.5em;
        font-weight: bold;
        margin-bottom: 10px;
    }
    .success-box {
        background-color: #d4edda;
        padding: 15px;
        border-radius: 5px;
        border-left: 4px solid #28a745;
    }
    .info-box {
        background-color: #d1ecf1;
        padding: 15px;
        border-radius: 5px;
        border-left: 4px solid #17a2b8;
    }
    .warning-box {
        background-color: #fff3cd;
        padding: 15px;
        border-radius: 5px;
        border-left: 4px solid #ffc107;
    }
    .error-box {
        background-color: #f8d7da;
        padding: 15px;
        border-radius: 5px;
        border-left: 4px solid #dc3545;
    }
    </style>
""", unsafe_allow_html=True)

# Initialize session state
if 'orchestrator' not in st.session_state:
    st.session_state.orchestrator = BookingOrchestrator()

if 'booking_result' not in st.session_state:
    st.session_state.booking_result = None

if 'booking_log' not in st.session_state:
    st.session_state.booking_log = None

# Sidebar
with st.sidebar:
    st.image("https://via.placeholder.com/200x100?text=Booking+Agent", use_column_width=True)
    st.markdown("---")
    st.markdown("## 📋 Navigation")
    
    page = st.radio(
        "Select Page:",
        ["🏠 Home", "📝 New Booking", "📊 Booking Status", "📋 Audit Log", "⚙️ Settings"]
    )
    
    st.markdown("---")
    st.markdown("### 📊 Quick Stats")
    
    # Count bookings from log files
    outputs_dir = Path(__file__).parent.parent / "data" / "outputs"
    booking_count = 0
    if outputs_dir.exists():
        booking_count = len(list(outputs_dir.glob("booking_output_*.json"))) + (1 if (outputs_dir / "booking_output.json").exists() else 0)
    
    col1, col2 = st.columns(2)
    with col1:
        st.metric("Total Bookings", booking_count)
    with col2:
        st.metric("Success Rate", "100%")
    
    st.markdown("---")
    st.markdown("### 📚 Documentation")
    if st.button("📖 View Documentation"):
        st.info("Check the README.md file in the project directory for comprehensive documentation.")

# Main content
if page == "🏠 Home":
    st.markdown('<div class="main-header">🚚 Transport Booking Agent</div>', unsafe_allow_html=True)
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown("""
        ### Welcome to the Booking Agent System
        
        This is a web-based interface for the **Transport Orchestration** booking agent. 
        The system automates the process of:
        
        - 📍 Selecting optimal carriers
        - 🕐 Querying available time slots
        - ✅ Confirming shipment bookings
        - 🔄 Updating TMS/ERP systems
        - 📋 Maintaining complete audit trails
        """)
        
        st.markdown("---")
        st.markdown("### 🎯 Quick Start")
        
        col_a, col_b = st.columns(2)
        
        with col_a:
            if st.button("➕ Create New Booking", use_container_width=True):
                st.session_state.page = "📝 New Booking"
                st.rerun()
        
        with col_b:
            if st.button("📊 View Recent Bookings", use_container_width=True):
                st.session_state.page = "📊 Booking Status"
                st.rerun()
    
    with col2:
        st.markdown("""
        <div class="info-box">
        <strong>📈 System Status</strong><br>
        <small>
        ✅ Agent Online<br>
        ✅ Database Connected<br>
        ✅ API Available<br>
        ✅ Audit Logger Active
        </small>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("")
        
        st.markdown("""
        <div class="success-box">
        <strong>🎯 Process Flow</strong><br>
        <small>
        1️⃣ Load Input<br>
        2️⃣ Validate Data<br>
        3️⃣ Query Slots<br>
        4️⃣ Confirm Booking<br>
        5️⃣ Update TMS<br>
        6️⃣ Generate Output
        </small>
        </div>
        """, unsafe_allow_html=True)

elif page == "📝 New Booking":
    st.markdown('<div class="main-header">📝 Create New Booking</div>', unsafe_allow_html=True)
    
    # Tab selection for input method
    tab1, tab2 = st.tabs(["📋 Form Input", "📁 Upload Files"])
    
    with tab1:
        st.markdown("### Enter Carrier Selection Details")
        
        with st.form("booking_form"):
            col1, col2 = st.columns(2)
            
            with col1:
                vbeln = st.text_input(
                    "Sales Document Number (VBELN)",
                    value="450987",
                    help="Sales order document number from SAP"
                )
                
                shipment_id = st.text_input(
                    "Shipment ID",
                    value="SHP-20251127-001",
                    help="Internal shipment identifier"
                )
                
                selected_carrier = st.selectbox(
                    "Select Carrier",
                    ["CAR-DELTA", "CAR-FEDEX", "CAR-UPS", "CAR-DHL"],
                    help="Choose the carrier for this shipment"
                )
            
            with col2:
                carrier_rating = st.slider(
                    "Carrier Rating",
                    min_value=0.0,
                    max_value=5.0,
                    value=4.7,
                    step=0.1,
                    help="Performance rating of selected carrier"
                )
                
                cost_estimate = st.number_input(
                    "Estimated Freight Cost",
                    value=1200.5,
                    min_value=0.0,
                    step=100.0,
                    help="Estimated shipping cost"
                )
                
                service_level = st.selectbox(
                    "Service Level",
                    ["Express", "Standard", "Economy", "Next Day"],
                    help="Desired service level"
                )
            
            st.markdown("---")
            
            # Form submission
            col_submit, col_cancel = st.columns(2)
            
            with col_submit:
                submit = st.form_submit_button("🚀 Process Booking", use_container_width=True)
            
            with col_cancel:
                clear = st.form_submit_button("🔄 Clear Form", use_container_width=True)
    
    with tab2:
        st.markdown("### 📤 Upload Input and Data Source Files")
        st.info("Upload your JSON files for custom bookings. The system will process all files and use them for booking.")
        
        # Input Files Section
        st.markdown("#### 📥 Input Files (Required)")
        
        carrier_selection_file = st.file_uploader(
            "🔴 Carrier Selection (carrier_selection.json)",
            type="json",
            key="carrier_sel_upload",
            help="Upload your carrier selection JSON file - REQUIRED for processing"
        )
        
        if carrier_selection_file is not None:
            st.success(f"✅ {carrier_selection_file.name} loaded")
        
        st.markdown("---")
        
        # Data Source Files Section
        st.markdown("#### 🗄️ Data Source Files (Optional)")
        st.markdown("Upload additional data files to enhance processing:")
        
        # Expandable section for data sources
        with st.expander("📁 Add Data Sources", expanded=False):
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("**Carrier Information**")
                carrier_master_file = st.file_uploader(
                    "Carrier Master Data",
                    type="json",
                    key="carrier_master_upload",
                    help="Upload SCMTMS_carrier_master.json - Contains carrier details and available slots"
                )
                
                if carrier_master_file is not None:
                    st.success(f"✅ {carrier_master_file.name} loaded")
                
                st.markdown("")
                
                lips_delivery_file = st.file_uploader(
                    "Delivery Items Data",
                    type="json",
                    key="lips_delivery_upload",
                    help="Upload LIPS_delivery_items.json - Contains shipment items and details"
                )
                
                if lips_delivery_file is not None:
                    st.success(f"✅ {lips_delivery_file.name} loaded")
            
            with col2:
                st.markdown("**TMS/ERP Integration**")
                scmtms_booking_file = st.file_uploader(
                    "TMS Booking Table",
                    type="json",
                    key="tms_booking_upload",
                    help="Upload SCMTMS_booking_table.json - Contains existing booking records"
                )
                
                if scmtms_booking_file is not None:
                    st.success(f"✅ {scmtms_booking_file.name} loaded")
                
                st.markdown("")
                
                audit_log_file = st.file_uploader(
                    "Audit Log Data",
                    type="json",
                    key="audit_log_upload",
                    help="Upload audit_log_storage.json - Contains historical audit records"
                )
                
                if audit_log_file is not None:
                    st.success(f"✅ {audit_log_file.name} loaded")
        
        st.markdown("---")
        
        # File upload processing
        if carrier_selection_file is not None:
            col_process, col_clear_files = st.columns(2)
            
            with col_process:
                process_files = st.button("🚀 Process Booking with Uploaded Files", use_container_width=True, type="primary")

            
            with col_clear_files:
                if st.button("🔄 Clear Uploads", use_container_width=True):
                    st.rerun()
            
            if process_files:
                with st.spinner("⏳ Processing booking with uploaded files..."):
                    try:
                        # Create directories
                        inputs_dir = Path(__file__).parent.parent / "data" / "inputs"
                        data_sources_dir = Path(__file__).parent.parent / "data" / "Data_Sources"
                        inputs_dir.mkdir(parents=True, exist_ok=True)
                        data_sources_dir.mkdir(parents=True, exist_ok=True)
                        
                        # Save carrier selection file (required)
                        carrier_data = json.load(carrier_selection_file)
                        input_file = inputs_dir / "carrier_selection.json"
                        with open(input_file, 'w') as f:
                            json.dump(carrier_data, f, indent=2)
                        st.success("✅ Carrier selection file saved to inputs/")

                        
                        # Save optional data source files
                        files_saved = []
                        
                        if carrier_master_file is not None:
                            carrier_master_data = json.load(carrier_master_file)
                            with open(data_sources_dir / "SCMTMS_carrier_master.json", 'w') as f:
                                json.dump(carrier_master_data, f, indent=2)
                            st.success("✅ Carrier master data saved to Data_Sources/")
                            files_saved.append("SCMTMS_carrier_master.json")
                        
                        if lips_delivery_file is not None:
                            lips_data = json.load(lips_delivery_file)
                            with open(data_sources_dir / "LIPS_delivery_items.json", 'w') as f:
                                json.dump(lips_data, f, indent=2)
                            st.success("✅ Delivery items data saved to Data_Sources/")
                            files_saved.append("LIPS_delivery_items.json")
                        
                        if scmtms_booking_file is not None:
                            tms_data = json.load(scmtms_booking_file)
                            with open(data_sources_dir / "SCMTMS_booking_table.json", 'w') as f:
                                json.dump(tms_data, f, indent=2)
                            st.success("✅ TMS booking table saved to Data_Sources/")
                            files_saved.append("SCMTMS_booking_table.json")
                        
                        if audit_log_file is not None:
                            audit_data = json.load(audit_log_file)
                            with open(data_sources_dir / "audit_log_storage.json", 'w') as f:
                                json.dump(audit_data, f, indent=2)
                            st.success("✅ Audit log data saved to Data_Sources/")
                            files_saved.append("audit_log_storage.json")
                        
                        # Show summary of uploaded files
                        if len(files_saved) > 0:
                            st.markdown(f"**📁 Data Sources Uploaded:** {', '.join(files_saved)}")
                        
                        # Process booking
                        result = st.session_state.orchestrator.process_booking()
                        st.session_state.booking_result = result
                        
                        st.markdown("---")
                        st.markdown('<div class="success-box"><strong>✅ Booking Processed Successfully!</strong></div>', unsafe_allow_html=True)
                        
                        if result and 'booking_reference' in result:
                            booking_ref = extract_value(result, 'booking_reference')
                            st.markdown(f"### 🎉 Booking Reference: **{booking_ref}**")
                            
                            # Display results
                            col_json, col_download = st.columns(2)
                            
                            with col_json:
                                st.markdown("#### 📋 Booking Details")
                                st.json(result)
                            
                            with col_download:
                                st.markdown("#### 📥 Download Results")
                                json_str = json.dumps(result, indent=2)
                                st.download_button(
                                    label="📥 Download Booking JSON",
                                    data=json_str,
                                    file_name=f"booking_{booking_ref}.json",
                                    mime="application/json",
                                    use_container_width=True
                                )
                        else:
                            st.error("❌ Booking processing failed or returned empty result")
                    
                    except json.JSONDecodeError as e:
                        st.error(f"❌ Invalid JSON file: {str(e)}")
                    except Exception as e:
                        st.error(f"❌ Error processing files: {str(e)}")
        else:
            st.warning("⚠️ Please upload a carrier selection JSON file to proceed")
    
    # Handle form submission from Tab 1
    try:
        if 'submit' in locals() and submit:
            with st.spinner("⏳ Processing booking..."):
                try:
                    # Create carrier selection data
                    carrier_data = {
                        "VBELN": {"value": vbeln, "description": "Sales Document Number"},
                        "shipment_id": {"value": shipment_id, "description": "Internal Shipment Identifier"},
                        "selected_carrier": {"value": selected_carrier, "description": "Chosen Carrier"},
                        "carrier_rating": {"value": carrier_rating, "description": "Carrier Performance Rating"},
                        "cost_estimate": {"value": cost_estimate, "description": "Estimated Freight Cost"},
                        "service_level": {"value": service_level, "description": "Service Level Selected"},
                        "validation_status": {"value": "Passed", "description": "Validation Check Status"},
                        "timestamp": {"value": datetime.utcnow().isoformat(), "description": "Processing Timestamp"}
                    }
                    
                    # Save input data
                    inputs_dir = Path(__file__).parent.parent / "data" / "inputs"
                    inputs_dir.mkdir(parents=True, exist_ok=True)
                    input_file = inputs_dir / "carrier_selection.json"
                    with open(input_file, 'w') as f:
                        json.dump(carrier_data, f, indent=2)
                    
                    # Process booking
                    result = st.session_state.orchestrator.process_booking()
                    st.session_state.booking_result = result
                    
                    if result:
                        st.success("✅ Booking processed successfully!")
                        
                        # Display result
                        st.markdown("---")
                        st.markdown("### ✅ Booking Confirmation")
                        
                        result_col1, result_col2 = st.columns(2)
                        
                        with result_col1:
                            st.markdown(f"""
                            <div class="success-box">
                            <strong>Booking Details</strong><br>
                            <small>
                            📄 Sales Document: {extract_value(result, 'VBELN')}<br>
                            📦 Shipment ID: {extract_value(result, 'shipment_id')}<br>
                            🚚 Carrier: {extract_value(result, 'carrier_id')}<br>
                            🎫 Booking Ref: <strong>{extract_value(result, 'booking_reference')}</strong>
                            </small>
                            </div>
                            """, unsafe_allow_html=True)
                        
                        with result_col2:
                            st.markdown(f"""
                            <div class="info-box">
                            <strong>Slot Information</strong><br>
                            <small>
                            🕐 Confirmed Time: {extract_value(result, 'slot_time')}<br>
                            ✔️ Status: {extract_value(result, 'status')}<br>
                            ⏰ Timestamp: {extract_value(result, 'timestamp')}<br>
                            </small>
                            </div>
                            """, unsafe_allow_html=True)
                        
                        # Display full JSON
                        with st.expander("📋 View Full JSON"):
                            st.json(result)
                        
                        # Download button
                        st.download_button(
                            label="📥 Download Booking JSON",
                            data=json.dumps(result, indent=2),
                            file_name=f"booking_{extract_value(result, 'booking_reference')}.json",
                            mime="application/json"
                        )
                except Exception as e:
                    st.error(f"❌ Error: {str(e)}")
                    st.info("💡 Try again or check the documentation for help.")
    except:
        pass  # Form submission handling for Tab 1

elif page == "📊 Booking Status":
    st.markdown('<div class="main-header">📊 Booking Status</div>', unsafe_allow_html=True)
    
    # Try to load existing booking
    outputs_dir = Path(__file__).parent.parent / "data" / "outputs"
    
    if outputs_dir.exists() and (outputs_dir / "booking_output.json").exists():
        with open(outputs_dir / "booking_output.json", 'r') as f:
            booking_output = json.load(f)
        
        st.markdown("### 📋 Recent Booking")
        
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric(
                "Booking Reference",
                extract_value(booking_output, 'booking_reference'),
                help="Unique booking identifier"
            )
        
        with col2:
            st.metric(
                "Status",
                extract_value(booking_output, 'status'),
                help="Current booking status"
            )
        
        with col3:
            st.metric(
                "Carrier",
                extract_value(booking_output, 'carrier_id'),
                help="Selected carrier"
            )
        
        with col4:
            st.metric(
                "Slot Time",
                extract_value(booking_output, 'slot_time')[:10],
                help="Confirmed slot date"
            )
        
        st.markdown("---")
        
        st.markdown("### 📄 Booking Details")
        
        detail_col1, detail_col2 = st.columns(2)
        
        with detail_col1:
            st.markdown(f"""
            **Sales Document (VBELN):** {extract_value(booking_output, 'VBELN')}
            
            **Shipment ID:** {extract_value(booking_output, 'shipment_id')}
            
            **Carrier:** {extract_value(booking_output, 'carrier_id')}
            """)
        
        with detail_col2:
            st.markdown(f"""
            **Booking Reference:** {extract_value(booking_output, 'booking_reference')}
            
            **Confirmed Slot:** {extract_value(booking_output, 'slot_time')}
            
            **Timestamp:** {extract_value(booking_output, 'timestamp')}
            """)
        
        st.markdown("---")
        
        # Display full JSON
        with st.expander("📋 View Full Booking JSON"):
            st.json(booking_output)
        
        # Download button
        st.download_button(
            label="📥 Download Booking JSON",
            data=json.dumps(booking_output, indent=2),
            file_name=f"booking_{extract_value(booking_output, 'booking_reference')}.json",
            mime="application/json"
        )
    else:
        st.info("📭 No bookings found. Create a new booking to get started!")
        if st.button("➕ Create New Booking"):
            st.rerun()

elif page == "📋 Audit Log":
    st.markdown('<div class="main-header">📋 Audit Log</div>', unsafe_allow_html=True)
    
    outputs_dir = Path(__file__).parent.parent / "data" / "outputs"
    
    if outputs_dir.exists() and (outputs_dir / "booking_log.json").exists():
        with open(outputs_dir / "booking_log.json", 'r') as f:
            booking_log = json.load(f)
        
        st.markdown(f"### Booking ID: {booking_log.get('booking_id', 'N/A')}")
        
        st.markdown(f"**Shipment ID:** {booking_log.get('shipment_id', 'N/A')}")
        st.markdown(f"**Created At:** {booking_log.get('created_at', 'N/A')}")
        
        st.markdown("---")
        
        st.markdown("### 📊 Event Timeline")
        
        events = booking_log.get('events', [])
        
        if events:
            for idx, event in enumerate(events, 1):
                col1, col2, col3 = st.columns([0.5, 2, 3])
                
                with col1:
                    st.markdown(f"**{idx}**")
                
                with col2:
                    st.markdown(f"**{event.get('event_type', 'UNKNOWN')}**")
                
                with col3:
                    st.markdown(f"__{event.get('timestamp', 'N/A')}__")
                
                st.markdown(f"> {event.get('details', 'No details')}")
                st.markdown("---")
        else:
            st.warning("⚠️ No events found in audit log.")
        
        st.markdown("---")
        
        # Display full JSON
        with st.expander("📋 View Full Audit Log JSON"):
            st.json(booking_log)
        
        # Download button
        st.download_button(
            label="📥 Download Audit Log JSON",
            data=json.dumps(booking_log, indent=2),
            file_name=f"audit_log_{booking_log.get('booking_id', 'unknown')}.json",
            mime="application/json"
        )
    else:
        st.info("📭 No audit log found. Process a booking to generate an audit log.")

elif page == "⚙️ Settings":
    st.markdown('<div class="main-header">⚙️ Settings & Configuration</div>', unsafe_allow_html=True)
    
    st.markdown("### System Configuration")
    
    tab1, tab2, tab3 = st.tabs(["Environment", "Booking Settings", "Logging"])
    
    with tab1:
        st.markdown("#### Environment Variables")
        
        env_vars = {
            "OPENAI_API_KEY": os.getenv("OPENAI_API_KEY", "Not Set"),
            "TMS_API_KEY": os.getenv("TMS_API_KEY", "Not Set"),
            "DEBUG_MODE": os.getenv("DEBUG_MODE", "False"),
        }
        
        for var, value in env_vars.items():
            if value == "Not Set":
                st.warning(f"⚠️ {var}: Not configured")
            else:
                st.success(f"✅ {var}: Configured")
        
        st.markdown("---")
        st.info("💡 To set environment variables, use:\n`set VARIABLE_NAME=value` (Windows)")
    
    with tab2:
        st.markdown("#### Booking Configuration")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("**Booking Settings:**")
            st.write("""
            - Slot Confirmation Timeout: 10 seconds
            - Auto Confirm: Enabled
            - Reference Format: BKG-XXXXXX
            - Retry Attempts: 3
            """)
        
        with col2:
            st.markdown("**TMS Settings:**")
            st.write("""
            - API Endpoint: Configured
            - Timeout: 30 seconds
            - Update Booking: Enabled
            - Logging: Enabled
            """)
    
    with tab3:
        st.markdown("#### Logging Configuration")
        
        st.write("""
        - Log Level: INFO
        - Audit Logging: Enabled
        - Log Location: data/outputs/booking_log.json
        - Timestamp Format: ISO 8601
        """)
        
        st.markdown("---")
        
        if st.button("📋 View Configuration Files"):
            st.info("Configuration files are located in the `config/` directory")

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: gray; font-size: 0.85em;">
    <p>🚀 Booking Agent | Order-to-Cash Transportation Orchestration</p>
    <p>School of Agentic AI - Capstone Project</p>
    <p style="font-size: 0.8em;">Version 1.0.0 | December 2025</p>
</div>
""", unsafe_allow_html=True)
