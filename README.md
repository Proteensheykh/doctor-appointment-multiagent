# 🏥 Doctor Appointment Multi-Agent System

A sophisticated multi-agent system built with LangGraph and LangChain for managing doctor appointments. The system uses specialized AI agents to handle information queries and appointment bookings through an intelligent supervisor that routes conversations between agents.

## 🎯 Purpose

This application streamlines the doctor appointment booking process by providing:
- **Intelligent Information Retrieval**: Check doctor availability by name or specialization
- **Automated Appointment Management**: Book, cancel, and reschedule appointments
- **Multi-Interface Access**: Both REST API and Streamlit web interface
- **Conversational AI**: Natural language interaction with specialized agents

## 🏗️ Architecture & Design

### System Architecture

![System Architecture](architecture.png)

### Multi-Agent Workflow

The system employs a **supervisor pattern** with specialized agents:

1. **Supervisor Agent**: Routes conversations and manages workflow
2. **Information Node**: Handles availability queries and FAQs
3. **Booking Node**: Manages appointment operations

### Component Overview

```
doctor-appointment-multi-agent/
├── 🤖 agents.py              # Multi-agent system implementation
├── 🚀 main.py                # FastAPI server endpoints
├── 🎨 streamlit_ui.py        # Web interface
├── 📊 data/                  # Doctor availability database
├── 🔧 toolkit/               # Agent tools and functions
├── 💬 prompt_library/        # System prompts and templates
├── 📋 data_models/           # Pydantic data validation models
├── ⚙️ utils/                 # LLM configuration and utilities
└── 📓 notebooks/             # Development and testing notebooks
```

## ✨ Features

### 🔍 Information Agent Capabilities
- Check doctor availability by specific doctor name
- Search availability by medical specialization
- Provide hospital FAQs and general information
- Support for multiple date formats and queries

### 📅 Booking Agent Capabilities
- **Book Appointments**: Schedule new appointments with available slots
- **Cancel Appointments**: Remove existing bookings
- **Reschedule Appointments**: Move appointments to different times
- **Validation**: Ensure all required parameters are provided

### 🎛️ Supported Specializations
- General Dentist
- Cosmetic Dentist
- Prosthodontist
- Pediatric Dentist
- Emergency Dentist
- Oral Surgeon
- Orthodontist

## 🚀 Setup & Installation

### Prerequisites
- Python 3.13+
- UV package manager
- OpenAI API key (for GPT-4)

### Installation Steps

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd doctor-appointment-multi-agent
   ```

2. **Install dependencies using UV**
   ```bash
   uv sync
   ```

3. **Set up environment variables**
   Create a `.env` file in the root directory:
   ```env
   OPENAI_API_KEY=your_openai_api_key_here
   ```

4. **Verify installation**
   ```bash
   uv run python -c "import langchain_core; print('Setup successful!')"
   ```

## 📖 Usage

### 🖥️ FastAPI Server

Start the REST API server:
```bash
uv run uvicorn main:app --reload --port 8002
```

**API Endpoints:**
- `POST /execute` - Process appointment requests
- `GET /docs` - Interactive API documentation
- `GET /redoc` - Alternative API documentation

**Example API Request:**
```json
{
  "id_number": 1000082,
  "messages": "Can you check availability for Kevin Anderson on 03-09-2024?"
}
```

### 🎨 Streamlit Web Interface

Launch the web interface:
```bash
uv run streamlit run streamlit_ui.py
```

The interface provides:
- User-friendly form for ID number and queries
- Real-time conversation with AI agents
- Clean display of appointment information

### 📓 Jupyter Notebook Development

Start Jupyter Lab for development:
```bash
uv run jupyter lab
```

Select the **"doctor-appointment-env"** kernel to access all project dependencies.

## 💡 Example Interactions

### Information Queries
```
User: "What slots are available for Kevin Anderson on 03-09-2024?"
System: "Kevin Anderson has several available slots on March 9, 2024:
- 08:00, 08:30, 11:30, 12:00, 12:30, 13:00, 14:00, 14:30, 15:00, 15:30, 16:00, 16:30"
```

### Booking Appointments
```
User: "Book an appointment with Kevin Anderson for 03-09-2024 at 14:30"
System: "Successfully booked your appointment with Kevin Anderson for March 9, 2024 at 14:30"
```

### Specialization Search
```
User: "Show me orthodontist availability for 03-09-2024"
System: "Available orthodontists on March 9, 2024:
Kevin Anderson - Available slots: 8:00 AM, 8:30 AM, 11:30 AM..."
```

## 🛠️ Technical Details

### Dependencies
- **LangChain Core**: Agent framework and tools
- **LangGraph**: Multi-agent workflow orchestration
- **FastAPI**: REST API server
- **Streamlit**: Web interface
- **Pydantic**: Data validation and modeling
- **Pandas**: Data manipulation and CSV handling
- **OpenAI**: Language model integration

### Data Models
- `DateTimeModel`: Validates DD-MM-YYYY HH:MM format
- `DateModel`: Validates DD-MM-YYYY format
- `IdentificationNumberModel`: Validates 7-8 digit patient IDs
- `UserQuery`: API request structure

### Configuration
- **LLM Model**: GPT-4o-mini (configurable)
- **Database**: CSV-based doctor availability storage
- **Environment**: UV-managed virtual environment

## 🔧 Development

### Adding New Features
1. **New Tools**: Add functions to `toolkit/tools.py`
2. **New Agents**: Extend the agent system in `agents.py`
3. **New Models**: Define data structures in `data_models/models.py`
4. **New Prompts**: Update templates in `prompt_library/prompts.py`

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🆘 Troubleshooting

### Common Issues

**Import Errors**
```bash
# Ensure you're using the UV environment
uv run python your_script.py
```

**API Key Issues**
```bash
# Verify your .env file contains:
OPENAI_API_KEY=your_actual_key_here
```

**Port Conflicts**
```bash
# Use different ports if needed
uv run uvicorn main:app --port 8003
uv run streamlit run streamlit_ui.py --server.port 8501
```

## 📞 Support

For issues and questions:
1. Check the troubleshooting section above
2. Review the API documentation at `/docs`
3. Examine the example interactions in notebooks/
4. Open an issue on the repository

---

**Built with ❤️ using LangChain, LangGraph, and modern Python tools**