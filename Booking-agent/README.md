# Booking Agent - AutoGen Multi-Agent System

An intelligent booking agent built with AutoGen framework for automated carrier booking management in transportation and logistics. This agent handles the complete booking workflow including carrier communication, slot booking, confirmation, and TMS/ERP integration.

## 🎯 Overview

The Booking Agent is part of a transportation orchestration system that automates the booking of shipment slots with carriers. It uses AutoGen's multi-agent architecture to coordinate multiple specialized agents that work together to ensure successful booking operations.

## 🤖 Agent Architecture

The Booking Agent uses a multi-agent system with the following components:

```
User Input
    ↓
[User Proxy Agent] ──→ Orchestrator and Feedback Provider
    ↓
[Booking Manager Agent] ──→ Primary Booking Logic Handler
    ↓
[Carrier API Agent] ──→ External Carrier System Communication
    ↓
[TMS Integration Agent] ──→ ERP/TMS System Interaction
    ↓
Booking Confirmation & TMS Update
```

### Agent Roles

1. **User Proxy Agent**: Orchestrates the workflow and provides feedback
2. **Booking Manager Agent**: Coordinates booking operations and decision-making
3. **Carrier API Agent**: Handles communication with carrier booking systems
4. **TMS Integration Agent**: Updates ERP/TMS systems with booking status

## ✨ Features

- **AutoGen Framework Integration**: Multi-agent orchestration using Microsoft's AutoGen
- **Streamlit Web UI**: User-friendly interface for booking operations
- **Mock API Support**: Development mode with simulated carrier APIs
- **Data Source Upload**: Upload custom data sources via web interface
- **Error Handling**: Robust error handling and retry logic
- **Audit Logging**: Complete logging of all booking activities
- **TMS Integration**: Updates SAP TMS and ERP systems

## 📁 Project Structure

```
Booking-agent/
├── README.md                          # This file
├── requirements.txt                   # Python dependencies
├── run_streamlit.bat                  # Windows launcher for UI
├── run.bat                           # Windows launcher for CLI
│
├── booking_agent.py                   # Main booking agent (CLI)
├── streamlit_app.py                   # Web UI application
├── data_handlers.py                   # Data processing logic
├── mock_api.py                       # Mock carrier API
├── utils.py                          # Utility functions
│
├── config/
│   ├── autogen_config.json           # AutoGen configuration
│   └── booking_config.yaml           # Booking agent settings
│
├── data/
│   ├── data_sources/                 # Carrier and TMS data
│   │   ├── carrier_booking_api_response.json
│   │   └── SCMTMS_booking_table.json
│   ├── inputs/                       # Input data
│   │   └── carrier_selection_from_selector.json
│   └── outputs/                      # Booking results
│       └── booking_confirmation_output.json
│
└── docs/                             # Documentation
    ├── API_DOCS.md
    ├── ARCHITECTURE.md
    ├── QUICK_START.md
    └── IMPLEMENTATION.md
```

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- pip package manager
- OpenAI API key (for AutoGen framework - optional)

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/KARTHIKEYA-ATTADA/Booking-agent.git
cd Booking-agent
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Set up environment variables** (Optional - for AutoGen mode)

Create a `.env` file in the root directory:
```env
OPENAI_API_KEY=your_openai_api_key_here
```

### Running the Application

#### Option 1: Web UI (Recommended)

**Windows:**
```bash
run_streamlit.bat
```

**Mac/Linux:**
```bash
streamlit run streamlit_app.py
```

Then open your browser to `http://localhost:8501`

#### Option 2: Command Line

**Windows:**
```bash
run.bat
```

**Mac/Linux:**
```bash
python booking_agent.py
```

**With AutoGen mode:**
```bash
python booking_agent.py --use-autogen
```

**Mock mode (no real APIs):**
```bash
python booking_agent.py --mock-mode
```

## 💻 Using the Web UI

The Streamlit web interface provides:

1. **Data Source Upload**: Upload your own carrier and TMS data files
2. **Booking Configuration**: Configure booking parameters
3. **Real-time Processing**: See booking progress in real-time
4. **Results Visualization**: View booking confirmation and logs
5. **Download Results**: Export booking results as JSON

### Steps:

1. Launch the web UI using `run_streamlit.bat`
2. Upload data sources (optional - sample data included)
3. Configure carrier selection input
4. Click "Process Booking"
5. View results and download confirmation

## 📊 Data Flow

### Input Data

The agent accepts carrier selection data from an upstream Carrier Selector Agent:

```json
{
  "selected_carrier": {
    "carrier_id": "CAR-001",
    "carrier_name": "Express Logistics",
    "service_type": "EXPRESS"
  },
  "shipment_details": {
    "sales_document": "450987",
    "material": "MAT-DELUXE-01",
    "quantity": 150
  }
}
```

### Output Data

The agent produces booking confirmation output:

```json
{
  "booking_reference": "BKG-20260122120000",
  "carrier_id": "CAR-001",
  "booking_status": "CONFIRMED",
  "slot_details": {
    "slot_time": "2026-01-25T10:00:00",
    "tracking_number": "TRK-123456"
  },
  "tms_update_status": "SUCCESS"
}
```

## 🔧 Configuration

### AutoGen Configuration

Edit `config/autogen_config.json`:

```json
{
  "llm_config": {
    "model": "gpt-4",
    "temperature": 0.7,
    "max_tokens": 1000
  }
}
```

### Booking Configuration

Edit `config/booking_config.yaml`:

```yaml
booking:
  retry_attempts: 3
  timeout: 30
  mock_mode: false
```

## 🧪 Development

### Mock Mode

For development without real APIs:

```python
from booking_agent import BookingAgent

agent = BookingAgent(mock_mode=True)
result = agent.run()
```

### Standalone Mode

Without AutoGen (simpler, no LLM required):

```python
agent = BookingAgent(use_autogen=False)
result = agent.run()
```

## 📖 Documentation

Detailed documentation is available in the repository:

- [API_DOCS.md](API_DOCS.md) - API reference and examples
- [ARCHITECTURE.md](ARCHITECTURE.md) - System design and components
- [QUICK_START.md](QUICK_START.md) - Getting started tutorial
- [IMPLEMENTATION.md](IMPLEMENTATION.md) - Technical implementation

## 🔐 Security

- API keys stored in environment variables
- Sensitive data masked in logs
- Secure HTTPS communication with carriers
- Audit trail for all operations

## 🤝 Contributing

Contributions are welcome! Please:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License.

## 👥 Authors

**Karthikeya Attada** - [KARTHIKEYA-ATTADA](https://github.com/KARTHIKEYA-ATTADA)

## 🙏 Acknowledgments

- School of Agentic AI - Capstone Project
- [AutoGen](https://github.com/microsoft/autogen) by Microsoft
- SAP TMS integration concepts
- [Streamlit](https://streamlit.io/) for the web framework

## 📞 Support

For questions or issues:
- Open an issue on [GitHub](https://github.com/KARTHIKEYA-ATTADA/Booking-agent/issues)
- Check the documentation files in this repository

## 🗺️ Roadmap

- [ ] Real-time carrier API integrations
- [ ] Advanced booking conflict resolution
- [ ] Multi-carrier parallel booking
- [ ] Machine learning for optimal slot selection
- [ ] Mobile app interface
- [ ] Integration with additional ERP systems
- [ ] Analytics dashboard

---

**Built with ❤️ using AutoGen and Agentic AI**
