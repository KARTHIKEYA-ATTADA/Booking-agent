# Implementation Guide

## Quick Start

### 1. Install Dependencies (2 minutes)
```bash
cd output_1
python -m venv venv
venv\Scripts\activate  # Windows
pip install -r requirements.txt
```

### 2. Set API Key (1 minute)
```bash
set OPENAI_API_KEY=your-key-here  # Windows
```

### 3. Run Agent (2 minutes)
```bash
python src/booking_agent.py
```

### 4. Check Output (1 minute)
```bash
type data/outputs/booking_output.json
type data/outputs/booking_log.json
```

---

## Detailed Implementation Steps

### Phase 1: Environment Setup (10 minutes)

#### Step 1.1: Create Virtual Environment
```bash
# Navigate to project root
cd c:\Users\attada.karthikeya\Desktop\Capstone\Transport_O2C_Sample_Data_SAP\Booking_Agent\output_1

# Create venv
python -m venv venv

# Activate (Windows)
venv\Scripts\activate

# Activate (macOS/Linux)
source venv/bin/activate
```

#### Step 1.2: Install Dependencies
```bash
# Upgrade pip first
python -m pip install --upgrade pip

# Install all requirements
pip install -r requirements.txt

# Verify installations
pip list
```

Expected output should include:
- pyautogen
- openai
- pyyaml
- requests
- python-dotenv

#### Step 1.3: Verify Installation
```bash
# Test imports
python -c "import autogen; print('AutoGen OK')"
python -c "import openai; print('OpenAI OK')"
python -c "import yaml; print('YAML OK')"
```

---

### Phase 2: Configuration (10 minutes)

#### Step 2.1: Set Environment Variables

**Windows PowerShell:**
```powershell
$env:OPENAI_API_KEY = "sk-proj-your-actual-key-here"
$env:TMS_API_KEY = "your-tms-key-here"

# Verify
echo $env:OPENAI_API_KEY
```

**Windows Command Prompt:**
```cmd
set OPENAI_API_KEY=sk-proj-your-actual-key-here
set TMS_API_KEY=your-tms-key-here

# Verify
echo %OPENAI_API_KEY%
```

**macOS/Linux:**
```bash
export OPENAI_API_KEY="sk-proj-your-actual-key-here"
export TMS_API_KEY="your-tms-key-here"

# Verify
echo $OPENAI_API_KEY
```

#### Step 2.2: Configure AutoGen
Edit `config/autogen_config.json`:
```json
{
    "model": "gpt-4",
    "api_key": "your-key-from-env",
    "temperature": 0.7,
    "max_tokens": 2048,
    "timeout": 30
}
```

#### Step 2.3: Configure Booking Settings
Edit `config/booking_config.yaml`:
```yaml
tms:
  api_endpoint: "https://your-tms.com/api"
  api_key: "from-env"

booking:
  slot_confirmation_wait: 10
  enable_auto_confirm: true
```

---

### Phase 3: Prepare Input Data (5 minutes)

#### Step 3.1: Create Input Directory
```bash
mkdir data\inputs 2>nul || true
```

#### Step 3.2: Place Carrier Selection Input

Create or copy to `data/inputs/carrier_selection.json`:
```json
{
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
        "value": "2025-11-27T11:51:03.283181",
        "description": "Processing Timestamp"
    }
}
```

---

### Phase 4: Execute Agent (5 minutes)

#### Step 4.1: Run Booking Agent
```bash
# Make sure venv is activated
venv\Scripts\activate

# Run the agent
python src/booking_agent.py
```

#### Step 4.2: Monitor Execution
You should see output like:
```
======================================================================
 BOOKING AGENT - ORDER-TO-CASH TRANSPORTATION ORCHESTRATION
======================================================================

============================================================
BOOKING AGENT - ORCHESTRATION START
============================================================

[Step 1] Loading carrier selection data...
[DataHandler] Carrier selection loaded successfully
[Log] CARRIER_SELECTION_LOADED: Carrier selection data retrieved successfully

[Step 2] Validating carrier selection...
[Log] VALIDATION_PASSED: Carrier selection validation successful

[Step 3] Querying available slots for carrier CAR-DELTA...
[Log] SLOTS_RETRIEVED: Retrieved 3 available slots
  Available slots: ['2025-11-28T09:00:00Z', '2025-11-28T14:00:00Z', '2025-11-29T10:00:00Z']

[Step 4] Selecting optimal slot...
[Log] SLOT_SELECTED: Slot selected: 2025-11-28T09:00:00Z
  Selected slot: 2025-11-28T09:00:00Z

[Step 5] Confirming booking with carrier API...
[Log] BOOKING_CONFIRMED: Booking confirmed with reference: BKG-123456
  Booking reference: BKG-123456

[Step 6] Updating TMS booking status...
[Log] TMS_UPDATED: TMS booking status updated successfully

[Step 7] Generating booking confirmation output...

[Step 8] Saving outputs...
[DataHandler] Booking output saved to data/outputs/booking_output.json
[DataHandler] Booking log saved to data/outputs/booking_log.json
[Log] BOOKING_COMPLETED: Booking process completed successfully

============================================================
BOOKING AGENT - ORCHESTRATION COMPLETED
Booking Reference: BKG-123456
Status: SUCCESS
============================================================
```

#### Step 4.3: Handle Execution Errors

**Error: OPENAI_API_KEY not set**
```
[WARNING] OPENAI_API_KEY not set. AutoGen agents will not function.
Solution: Set environment variable before running
```

**Error: Module not found**
```
ModuleNotFoundError: No module named 'autogen'
Solution: pip install -r requirements.txt
```

**Error: Input file not found**
```
[DataHandler] Input file not found. Creating sample data...
Solution: Normal behavior - creates sample data automatically
```

---

### Phase 5: Verify Output (5 minutes)

#### Step 5.1: Check Output Files
```bash
# List output files
dir data\outputs\

# View booking output
type data\outputs\booking_output.json

# View booking log
type data\outputs\booking_log.json
```

#### Step 5.2: Validate Output Format
Booking output should contain:
- ✓ VBELN (from input)
- ✓ shipment_id (from input)
- ✓ carrier_id (from input)
- ✓ booking_reference (generated: BKG-XXXXXX)
- ✓ slot_time (from available slots)
- ✓ status (should be "Confirmed")
- ✓ timestamp (ISO format with Z)

Booking log should contain:
- ✓ booking_id (same as booking_reference)
- ✓ shipment_id
- ✓ created_at timestamp
- ✓ events array with multiple entries:
  - CARRIER_SELECTION_LOADED
  - VALIDATION_PASSED
  - SLOTS_RETRIEVED
  - SLOT_SELECTED
  - BOOKING_CONFIRMED
  - TMS_UPDATED
  - BOOKING_COMPLETED

---

### Phase 6: Advanced Configuration (15 minutes)

#### Step 6.1: Enable Logging
Create `logs/` directory:
```bash
mkdir logs
```

Update `config/booking_config.yaml`:
```yaml
logging:
  level: "DEBUG"
  file: "logs/booking_agent.log"
```

Run with verbose:
```bash
python src/booking_agent.py --verbose
```

#### Step 6.2: Test with Different Carriers
Modify `data/inputs/carrier_selection.json`:
```json
{
  ...
  "selected_carrier": {
    "value": "CAR-FEDEX",  // Change carrier
    ...
  }
  ...
}
```

Run again:
```bash
python src/booking_agent.py
```

#### Step 6.3: Custom Slot Selection
Edit `src/utils.py` function `select_best_slot()`:
```python
def select_best_slot(available_slots, preferences=None):
    """Select slot based on business logic."""
    if preferences:
        # Custom logic here
        return select_by_preferences(available_slots, preferences)
    return available_slots[0]
```

---

### Phase 7: Integration Testing (20 minutes)

#### Step 7.1: Test Mock Mode
```bash
python src/booking_agent.py --mock-mode
```

This uses mock APIs without real carrier connections.

#### Step 7.2: Test Standalone Mode (No AutoGen)
```bash
python src/booking_agent.py --standalone
```

Uses core orchestrator without AutoGen agents.

#### Step 7.3: Test with Different Inputs
Create test file: `test_multiple_carriers.py`
```python
import json
from src.data_handlers import BookingOrchestrator

carriers = ["CAR-DELTA", "CAR-FEDEX", "CAR-UPS"]
for carrier in carriers:
    # Create input for each carrier
    # Run orchestrator
    # Verify output
    pass
```

Run:
```bash
python test_multiple_carriers.py
```

---

### Phase 8: Production Deployment (30 minutes)

#### Step 8.1: Configure Real API Keys
```bash
# Get actual TMS/ERP API keys from your organization
# Update environment variables

set OPENAI_API_KEY=sk-proj-real-key
set TMS_API_KEY=real-tms-key
set CARRIER_API_KEY=real-carrier-key
```

#### Step 8.2: Update API Endpoints
Edit `config/booking_config.yaml`:
```yaml
tms:
  api_endpoint: "https://your-real-tms.example.com/api"
  api_key: "${TMS_API_KEY}"

carriers:
  api_base_url: "https://real-carrier-api.example.com"
```

#### Step 8.3: Implement Real API Calls
Replace MockCarrierAPI with actual implementations in `src/mock_api.py`:
```python
def get_available_slots(self, carrier_id: str):
    # Replace with real API call
    response = requests.get(
        f"{self.api_base_url}/carriers/{carrier_id}/slots",
        headers={"Authorization": f"Bearer {self.api_key}"}
    )
    return response.json()
```

#### Step 8.4: Add Error Recovery
```python
try:
    result = api_call()
except requests.ConnectionError:
    print("API unavailable, retrying...")
    time.sleep(5)
    result = api_call()  # Retry
```

#### Step 8.5: Enable Audit Trail
Make sure audit logging is enabled:
```yaml
logging:
  level: "INFO"
  file: "logs/booking_agent.log"
```

---

## Common Workflows

### Workflow 1: Single Booking
```bash
venv\Scripts\activate
python src/booking_agent.py
# Check outputs
type data\outputs\booking_output.json
```

### Workflow 2: Batch Processing
Create `batch_process.py`:
```python
import json
import subprocess

with open("batch_input.json") as f:
    bookings = json.load(f)

for booking in bookings:
    # Write to input file
    # Run agent
    # Collect results
    pass
```

### Workflow 3: Scheduled Execution
Use Windows Task Scheduler or cron:
```bash
# Create scheduler task to run every hour
schtasks /create /tn BookingAgent /tr "python c:\path\to\booking_agent.py" /sc hourly
```

### Workflow 4: Error Recovery
```bash
# Run with retry
python src/booking_agent.py --retry 3 --retry-delay 5
```

---

## Troubleshooting Checklist

- [ ] Python 3.8+ installed
- [ ] Virtual environment activated
- [ ] All requirements installed (`pip list`)
- [ ] OPENAI_API_KEY set and valid
- [ ] Input file exists (`data/inputs/carrier_selection.json`)
- [ ] Output directory writable (`data/outputs/`)
- [ ] No syntax errors (`python -m py_compile src/*.py`)
- [ ] AutoGen working (`python -c "import autogen"`)

## Next Steps

1. ✅ Complete Phase 1-8 above
2. ⬜ Integrate with Carrier Selector Agent output
3. ⬜ Integrate with Load Tender Agent input
4. ⬜ Set up production credentials
5. ⬜ Configure monitoring & alerts
6. ⬜ Performance testing
7. ⬜ Production deployment
