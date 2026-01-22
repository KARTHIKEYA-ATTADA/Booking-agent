# Setup Instructions

Complete guide to set up and run the Booking Agent.

## Prerequisites

- **Python**: Version 3.8 or higher
- **pip**: Python package installer
- **Git**: For cloning the repository
- **OpenAI API Key**: (Optional) For AutoGen mode

## Step-by-Step Installation

### 1. Clone the Repository

```bash
git clone https://github.com/KARTHIKEYA-ATTADA/Booking-agent.git
cd Booking-agent
```

### 2. Create Virtual Environment (Recommended)

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**Mac/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment (Optional)

For AutoGen mode, create a `.env` file:

```bash
# Windows
echo OPENAI_API_KEY=your_api_key_here > .env

# Mac/Linux
echo "OPENAI_API_KEY=your_api_key_here" > .env
```

### 5. Verify Installation

```bash
python booking_agent.py --help
```

## Running the Application

### Web Interface (Streamlit)

**Windows:**
```bash
run_streamlit.bat
```

**Mac/Linux:**
```bash
streamlit run streamlit_app.py
```

Access at: `http://localhost:8501`

### Command Line Interface

**Basic run:**
```bash
python booking_agent.py
```

**With AutoGen:**
```bash
python booking_agent.py --use-autogen
```

**Mock mode (no APIs):**
```bash
python booking_agent.py --mock-mode
```

## Directory Structure

After setup, your directory should look like:

```
Booking-agent/
├── booking_agent.py
├── streamlit_app.py
├── data_handlers.py
├── mock_api.py
├── utils.py
├── requirements.txt
├── config/
│   ├── autogen_config.json
│   └── booking_config.yaml
└── data/
    ├── data_sources/
    ├── inputs/
    └── outputs/
```

## Troubleshooting

### Import Errors

```bash
pip install --upgrade -r requirements.txt
```

### Port Already in Use (Streamlit)

```bash
streamlit run streamlit_app.py --server.port 8502
```

### AutoGen Not Working

1. Check `.env` file exists
2. Verify OPENAI_API_KEY is set
3. Try standalone mode: `python booking_agent.py --no-autogen`

### Data Files Not Found

Ensure you're running commands from the repository root directory.

## Updating

```bash
git pull origin main
pip install --upgrade -r requirements.txt
```

## Uninstallation

```bash
# Deactivate virtual environment
deactivate

# Remove directory
cd ..
rm -rf Booking-agent  # Mac/Linux
rmdir /s Booking-agent  # Windows
```

## Support

- GitHub Issues: https://github.com/KARTHIKEYA-ATTADA/Booking-agent/issues
- Documentation: See README.md and docs/

## Next Steps

After installation:
1. Read [QUICK_START.md](QUICK_START.md)
2. Try the web interface
3. Explore sample data in `data/` directory
4. Check [ARCHITECTURE.md](ARCHITECTURE.md) for system details
