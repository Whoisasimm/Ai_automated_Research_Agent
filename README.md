# 🔍 AI Research Agent

> A sophisticated AI-powered research assistant that performs comprehensive investigations and produces professional, NYT-style research reports on any topic.

[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![OpenAI](https://img.shields.io/badge/OpenAI-GPT--4-412991.svg)](https://openai.com/)

## 📋 Overview

The AI Research Agent is an intelligent system that combines web search capabilities with advanced AI to conduct thorough research investigations. It searches multiple sources, cross-references information, analyzes data, and produces well-structured, professional reports suitable for business, academic, or personal use.

### ✨ Key Features

- 🌐 **Multi-Source Research**: Searches and analyzes content from diverse authoritative sources
- 📊 **Fact-Checking**: Cross-references information across multiple sources for accuracy
- ✍️ **Professional Writing**: Generates NYT-style reports with proper structure and citations
- 🤖 **Multiple AI Models**: Support for GPT-4o, GPT-4o-mini, and GPT-4-turbo
- 💬 **Interactive Mode**: Ask questions and get research reports in real-time
- 📦 **Batch Processing**: Process multiple research topics automatically
- 🗄️ **Conversation History**: Maintains context across multiple queries
- 🎯 **Configurable**: Easy-to-customize research parameters and output formats

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- OpenAI API key ([Get one here](https://platform.openai.com/api-keys))

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/whoisasimmm/ai-research-agent.git
cd ai-research-agent
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Set up your API key**

Choose one of these methods:

**Option A: Environment Variable (Recommended)**
```bash
# Windows PowerShell
$env:OPENAI_API_KEY = "your-api-key-here"

# Linux/Mac
export OPENAI_API_KEY="your-api-key-here"
```

**Option B: .env File**
Create a `.env` file in the project root:
```env
OPENAI_API_KEY=your-api-key-here
```

**Option C: Interactive Prompt**
The script will prompt you for the key on first run.

### Usage

Run the script:
```bash
python research_agent.py
```

The agent will guide you through:
1. API key setup (if needed)
2. Model selection (GPT-4o, GPT-4o-mini, GPT-4-turbo)
3. Mode selection (Interactive, Batch, or Quick Query)

## 🎮 Usage Modes

### 1. Interactive Mode
Ask research questions one at a time with full conversational context.

```bash
🔍 Research Topic: Analyze the impact of quantum computing on cryptography
```

### 2. Batch Mode
Process multiple predefined research topics automatically.

### 3. Quick Query Mode
Execute a single research query and exit.

## 📚 Example Research Topics

### 🤖 Technology & AI
- "Analyze the current state of large language models and their societal impact"
- "Investigate quantum computing breakthroughs and practical applications"
- "Explore the development of brain-computer interface technologies"

### 🌍 Environment & Sustainability
- "Report on carbon capture technologies and their effectiveness"
- "Investigate global renewable energy adoption and challenges"
- "Analyze sustainable aviation fuel development and deployment"

### 🧬 Healthcare & Biotech
- "Explore CRISPR gene editing advances and ethical considerations"
- "Analyze AI's role in drug discovery and personalized medicine"
- "Research longevity science and anti-aging breakthroughs"

### 💼 Business & Economy
- "Examine the future of work and remote collaboration technologies"
- "Investigate cryptocurrency regulation and institutional adoption"
- "Analyze the impact of AI on job markets and workforce transformation"

## 📖 Report Structure

Each research report includes:

- **Executive Summary**: Concise overview of key findings
- **Background & Context**: Historical and current landscape
- **Key Findings**: Main discoveries with expert insights and statistics
- **Impact Analysis**: Current implications and stakeholder perspectives
- **Future Outlook**: Emerging trends and predictions
- **Expert Insights**: Quotes and analysis from industry leaders
- **Sources & Methodology**: Complete source list and research approach

## ⚙️ Configuration

### Model Selection
Choose from available OpenAI models:
- `gpt-4o` - Most capable, best for complex research (default)
- `gpt-4o-mini` - Faster and more cost-effective
- `gpt-4-turbo` - Balance of speed and capability

### Debug Mode
Enable debug mode to see detailed agent reasoning and tool calls:
```python
debug_mode = True
```

## 🛠️ Advanced Usage

### Customizing Research Instructions

Edit the agent configuration in `research_agent.py`:

```python
agent = Agent(
    model=OpenAIChat(id="gpt-4o", api_key=api_key),
    instructions="Your custom research instructions...",
    # ... other parameters
)
```

### Adding Custom Tools

Extend the agent's capabilities by adding more tools:

```python
from agno.tools.your_tool import YourTool

agent = Agent(
    tools=[DuckDuckGoTools(), Newspaper4kTools(), YourTool()],
    # ... other parameters
)
```

## 📁 Project Structure

```
ai-research-agent/
├── research_agent.py      # Main application script
├── requirements.txt       # Python dependencies
├── .env.example          # Example environment variables
├── .gitignore            # Git ignore rules
├── README.md             # This file
├── LICENSE               # MIT License
└── tmp/                  # Database and cache files (auto-created)
    └── research_agent.db
```

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request. For major changes:

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## ⚠️ Disclaimer

This tool uses AI to generate research reports. While it strives for accuracy by cross-referencing multiple sources, always verify critical information independently. The quality of research depends on:
- Available online sources
- AI model capabilities
- Search result quality
- Topic complexity

## 🙏 Acknowledgments

- Built with [Agno](https://github.com/agno-agi/agno) - AI agent framework
- Powered by [OpenAI](https://openai.com/) language models
- Web search via [DuckDuckGo](https://duckduckgo.com/)
- Content extraction using [Newspaper4k](https://github.com/AndyTheFactory/newspaper4k)

## 📧 Support

If you encounter any issues or have questions:
- Open an issue on GitHub
- Check existing issues for solutions
- Review the documentation

## 🔄 Changelog

### Version 1.0.0 (2025-11-29)
- Initial release
- Interactive, batch, and quick query modes
- Multiple AI model support
- Professional report generation
- Web search and content extraction
- Conversation history and context management

---

**Made with ❤️ by research_automated-agent.py**

⭐ Star this repo if you find it helpful!
