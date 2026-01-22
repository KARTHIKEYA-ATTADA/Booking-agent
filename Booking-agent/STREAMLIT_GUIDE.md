# Streamlit Frontend Setup & Usage Guide

## Overview
This guide explains how to set up and run the Streamlit web interface for the Booking Agent.

---

## What is Streamlit?

Streamlit is a Python library that makes it easy to create custom web apps for machine learning and data science. It provides:
- ✅ Interactive UI components
- ✅ Real-time data visualization
- ✅ Easy integration with Python code
- ✅ No JavaScript required
- ✅ Hot reload functionality

---

## Installation

### Step 1: Install Streamlit
```bash
pip install streamlit>=1.28.0
```

Or update requirements and install:
```bash
pip install -r requirements.txt
```

### Step 2: Verify Installation
```bash
streamlit --version
```

Expected output: `Streamlit, version X.X.X`

---

## Running the Streamlit App

### Option 1: Quick Start (Recommended)
```bash
cd "c:\Users\attada.karthikeya\Desktop\Capstone\Transport_O2C_Sample_Data_SAP\Booking_Agent\output_1"
streamlit run src/streamlit_app.py
```

### Option 2: With Custom Port
```bash
streamlit run src/streamlit_app.py --server.port 8502
```

### Option 3: Run in Development Mode
```bash
streamlit run src/streamlit_app.py --logger.level=debug
```

---

## What You'll See

The Streamlit app opens in your browser at:
```
http://localhost:8501
```

### Application Structure

```
┌─────────────────────────────────────────────────────┐
│              🚚 Transport Booking Agent              │
├─────────────────────────────────────────────────────┤
│  Sidebar (Left)          │      Main Content         │
│  ├─ Navigation           │                           │
│  ├─ Quick Stats          │  📝 Form or Results      │
│  ├─ Documentation        │                           │
│                          │                           │
└─────────────────────────────────────────────────────┘
```

---

## Features & Pages

### 🏠 Home Page
- Overview of the booking system
- Quick start buttons
- System status
- Process flow diagram

**Access**: Default landing page

### 📝 New Booking Page
- Form to enter booking details:
  - Sales Document Number (VBELN)
  - Shipment ID
  - Carrier Selection
  - Carrier Rating
  - Freight Cost
  - Service Level
- Process booking button
- View confirmation with booking reference
- Download JSON output

**Access**: Click "📝 New Booking" in sidebar

**Example Input**:
```
VBELN: 450987
Shipment ID: SHP-20251127-001
Carrier: CAR-DELTA
Rating: 4.7
Cost: 1200.5
Service Level: Express
```

**Example Output**:
```json
{
  "booking_reference": "BKG-161688",
  "slot_time": "2025-11-28T09:00:00Z",
  "status": "Confirmed"
}
```

### 📊 Booking Status Page
- View recent bookings
- Display booking details
- Show booking metrics
- Download booking JSON

**Access**: Click "📊 Booking Status" in sidebar

**Shows**:
- Booking Reference
- Current Status
- Carrier Information
- Confirmed Slot Time
- Full JSON details

### 📋 Audit Log Page
- View complete event timeline
- See all booking events with timestamps
- Display event details
- Download audit log JSON

**Access**: Click "📋 Audit Log" in sidebar

**Events Shown**:
1. CARRIER_SELECTION_LOADED
2. VALIDATION_PASSED
3. SLOTS_RETRIEVED
4. SLOT_SELECTED
5. BOOKING_CONFIRMED
6. TMS_UPDATED
7. BOOKING_COMPLETED

### ⚙️ Settings Page
- View environment configuration
- Check system settings
- View logging configuration
- Access configuration files

**Access**: Click "⚙️ Settings" in sidebar

---

## Common Workflows

### Workflow 1: Create a New Booking (5 minutes)

1. **Open App**
   ```bash
   streamlit run src/streamlit_app.py
   ```
   → Automatically opens in browser

2. **Navigate**
   - Click "📝 New Booking" in sidebar

3. **Fill Form**
   - Enter carrier selection details
   - Adjust values as needed
   - Click "🚀 Process Booking"

4. **View Results**
   - See booking confirmation
   - Note the booking reference (BKG-XXXXXX)
   - Download JSON if needed

5. **Next Steps**
   - View in "📊 Booking Status"
   - Check "📋 Audit Log" for events

### Workflow 2: Check Booking Status (2 minutes)

1. **Open App**
   ```bash
   streamlit run src/streamlit_app.py
   ```

2. **Navigate**
   - Click "📊 Booking Status" in sidebar

3. **View Details**
   - See recent booking metrics
   - Review all booking details
   - Download JSON

### Workflow 3: Review Audit Trail (2 minutes)

1. **Open App**
   ```bash
   streamlit run src/streamlit_app.py
   ```

2. **Navigate**
   - Click "📋 Audit Log" in sidebar

3. **Review Events**
   - See all events with timestamps
   - Read event details
   - Download full audit log

---

## Form Fields Explained

### Sales Document Number (VBELN)
- **Purpose**: SAP sales order identifier
- **Format**: Numbers (e.g., 450987)
- **Required**: Yes
- **Example**: 450987

### Shipment ID
- **Purpose**: Internal shipment identifier
- **Format**: SHP-YYYYMMDD-XXX
- **Required**: Yes
- **Example**: SHP-20251127-001

### Select Carrier
- **Purpose**: Choose carrier for shipment
- **Options**: CAR-DELTA, CAR-FEDEX, CAR-UPS, CAR-DHL
- **Required**: Yes
- **Default**: CAR-DELTA

### Carrier Rating
- **Purpose**: Performance rating of carrier
- **Range**: 0.0 to 5.0
- **Default**: 4.7
- **Step**: 0.1

### Estimated Freight Cost
- **Purpose**: Freight cost in USD
- **Range**: 0.0 to unlimited
- **Default**: 1200.5
- **Step**: 100.0

### Service Level
- **Purpose**: Desired service level
- **Options**: Express, Standard, Economy, Next Day
- **Default**: Express
- **Impact**: Affects slot availability

---

## Output Downloads

The app provides download buttons for:

### 1. Booking JSON
- **File Format**: JSON
- **Naming**: `booking_BKG-XXXXXX.json`
- **Contains**: All booking details
- **Use**: Send to Load Tender Agent

### 2. Audit Log JSON
- **File Format**: JSON
- **Naming**: `audit_log_BKG-XXXXXX.json`
- **Contains**: All events with timestamps
- **Use**: Compliance & audit trail

---

## Troubleshooting

### Issue 1: App Won't Start
**Error**: `streamlit: command not found`

**Solution**:
```bash
pip install streamlit
```

### Issue 2: Port Already in Use
**Error**: `Address already in use`

**Solution**:
```bash
streamlit run src/streamlit_app.py --server.port 8502
```

### Issue 3: Module Import Error
**Error**: `ModuleNotFoundError: No module named 'data_handlers'`

**Solution**:
```bash
# Make sure you're running from output_1 directory
cd output_1
streamlit run src/streamlit_app.py
```

### Issue 4: API Key Not Configured
**Message**: `⚠️ OPENAI_API_KEY: Not configured`

**Solution** (Optional, not needed for mock mode):
```bash
set OPENAI_API_KEY=your-key-here
streamlit run src/streamlit_app.py
```

### Issue 5: No Bookings Showing
**Issue**: Audit log or booking status pages are empty

**Solution**:
1. Create a new booking first (📝 New Booking page)
2. Or check file paths in `data/outputs/`

---

## Advanced Usage

### Custom Port Configuration
```bash
streamlit run src/streamlit_app.py --server.port 9000
```

### Enable Remote Access
```bash
streamlit run src/streamlit_app.py --server.address 0.0.0.0
```

### Change Theme
Edit `.streamlit/config.toml`:
```toml
[theme]
primaryColor = "#FF6B6B"
backgroundColor = "#FFFFFF"
secondaryBackgroundColor = "#F0F2F6"
textColor = "#262730"
```

### Hide Menu
```bash
streamlit run src/streamlit_app.py --client.showErrorDetails=false
```

---

## Browser Compatibility

✅ **Supported**:
- Chrome/Chromium (recommended)
- Firefox
- Safari
- Edge

⚠️ **Best Experience**:
- Modern browsers (released 2021+)
- JavaScript enabled
- 1024x768 minimum resolution

---

## Performance Tips

1. **First Load**: May take 2-3 seconds
2. **Subsequent Loads**: Instant (hot reload)
3. **Processing**: ~5 seconds per booking
4. **Browser Cache**: Clear if issues occur

---

## Keyboard Shortcuts

| Key | Action |
|-----|--------|
| `R` | Rerun app |
| `C` | Clear cache |
| `D` | Open developer tools |

---

## File Structure Used

```
output_1/
├── src/
│   ├── streamlit_app.py      ← Frontend
│   ├── booking_agent.py      ← Backend
│   ├── data_handlers.py      ← Business logic
│   └── utils.py              ← Utilities
├── data/
│   ├── inputs/               ← Form inputs saved here
│   └── outputs/              ← Results saved here
├── requirements.txt          ← Includes streamlit
└── config/
    └── booking_config.yaml   ← Configuration
```

---

## Integration with Backend

The Streamlit app:
1. ✅ Loads booking form input
2. ✅ Calls `BookingOrchestrator.process_booking()`
3. ✅ Displays results in UI
4. ✅ Saves outputs to `data/outputs/`
5. ✅ Reads audit logs
6. ✅ Provides download buttons

**No manual file operations needed** - UI handles everything!

---

## Next Steps After Using Streamlit

1. **Create a Booking**
   - Use the form in "📝 New Booking"
   - Submit and get booking reference

2. **Verify Results**
   - Check "📊 Booking Status"
   - Review "📋 Audit Log"

3. **Download & Use**
   - Download booking JSON
   - Send to Load Tender Agent
   - Continue orchestration

4. **Monitor**
   - Check settings page
   - Review configuration

---

## Support & Help

| Need | Solution |
|------|----------|
| App won't start | Reinstall streamlit: `pip install --upgrade streamlit` |
| Forms not working | Check JavaScript is enabled in browser |
| Slow performance | Close other browser tabs, clear cache |
| Port in use | Use `--server.port XXXX` flag |
| Module errors | Run from `output_1` directory |

---

## Advanced Features Available

- **Real-time Updates**: Form inputs update instantly
- **Session State**: App remembers your inputs
- **Download Buttons**: Export booking details
- **Responsive Design**: Works on desktop & tablet
- **Error Handling**: Clear error messages displayed
- **Status Indicators**: Visual feedback for operations

---

## Streamlit Configuration File

Create `.streamlit/config.toml` for custom settings:

```toml
[client]
showErrorDetails = true

[logger]
level = "info"

[theme]
base = "light"

[server]
port = 8501
headless = false
```

---

## Command Reference

```bash
# Run app
streamlit run src/streamlit_app.py

# With custom port
streamlit run src/streamlit_app.py --server.port 8502

# Debug mode
streamlit run src/streamlit_app.py --logger.level=debug

# Disable browser opening
streamlit run src/streamlit_app.py --server.headless true

# Help
streamlit --help
```

---

## Common Port Numbers

| Port | Service |
|------|---------|
| 8501 | Default Streamlit |
| 8502 | Alternative Streamlit |
| 3000 | React (if used) |
| 5000 | Flask (if used) |

---

## Architecture

```
┌─────────────────────────────────────┐
│    Streamlit Web Interface          │
│  (streamlit_app.py)                 │
├─────────────────────────────────────┤
│  ├─ Page: Home                      │
│  ├─ Page: New Booking (Form)        │
│  ├─ Page: Booking Status            │
│  ├─ Page: Audit Log                 │
│  └─ Page: Settings                  │
└────────────┬────────────────────────┘
             │
             ▼
┌─────────────────────────────────────┐
│    Backend Orchestrator             │
│  (data_handlers.py)                 │
├─────────────────────────────────────┤
│  ├─ BookingDataHandler              │
│  └─ BookingOrchestrator (8 steps)   │
└────────────┬────────────────────────┘
             │
             ▼
┌─────────────────────────────────────┐
│    Utilities & Mock APIs            │
│  (utils.py, mock_api.py)            │
├─────────────────────────────────────┤
│  ├─ Validation                      │
│  ├─ Data transformation             │
│  └─ Mock API calls                  │
└─────────────────────────────────────┘
```

---

**Version**: 1.0.0  
**Last Updated**: 2025-12-22  
**Status**: ✅ Ready to Use
