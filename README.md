# AI Research Assistant

A simple AI-powered research assistant that can search the web and Wikipedia to generate comprehensive research summaries on any topic.

## What This Project Does

This project creates an AI agent that:
- Takes your research questions as input
- Searches DuckDuckGo and Wikipedia for relevant information
- Combines the results into a professional summary
- Provides structured output with sources, word count, and tools used

Perfect for students, researchers, or anyone who needs quick, reliable information on various topics!

## Prerequisites

Before you start, make sure you have:
- Python 3.8 or higher installed on your computer
- An API key for at least one of these AI services:
  - **Google Gemini** (recommended for beginners - free tier available)
  - **OpenAI GPT** (requires paid account)
  - **Anthropic Claude** (requires paid account)
- Basic familiarity with command line/terminal

## Installation

### Step 1: Clone or Download the Project
```bash
git clone https://github.com/PixelAlgorithm/research-agent.git
cd research-agent
```
Or download the ZIP file from [GitHub](https://github.com/PixelAlgorithm/research-agent) and extract it.

### Step 2: Install Required Packages
Open your terminal/command prompt in the project folder and run:
```bash
pip install -r requirements.txt
```

### Step 3: Set Up Your AI API Key

1. Create a file called `.env` in your project folder
2. Add ONE of these API keys:

**Option 1: Google Gemini (Recommended)**
```
GOOGLE_API_KEY=your_google_api_key_here
```

**Option 2: OpenAI GPT**
```
OPENAI_API_KEY=your_openai_api_key_here
```

**Option 3: Anthropic Claude**
```
ANTHROPIC_API_KEY=your_anthropic_api_key_here
```

**How to get API keys:**
- **Google Gemini**: Go to [Google AI Studio](https://aistudio.google.com/) → Get API Key
- **OpenAI**: Go to [OpenAI Platform](https://platform.openai.com/) → API Keys  
- **Claude**: Go to [Anthropic Console](https://console.anthropic.com/) → API Keys

**Important:** Never share your API key or upload the `.env` file to GitHub!

## Project Structure

```
research-agent/
├── main.py              # Main application 
├── tools.py             # Search tools
├── requirements.txt     # Python packages
├── .env                # Your API key (create this)
└── README.md           # Instructions
```

## How to Use

1. Open terminal and go to the project folder
2. Run: `python main.py`
3. Type your research question
4. Get your research summary!

## Example

```
Enter your query: renewable energy

Topic: Renewable Energy
Summary: Renewable energy comes from sources that naturally replenish themselves...
Sources: ['Wikipedia', 'DuckDuckGo Search']
Tools Used: ['wikipedia', 'duckduckgo_search']
Word Count: 156
```

## Understanding the Output

The program provides structured output including:
- **Topic**: The main subject of your query
- **Summary**: A comprehensive overview of the topic (minimum 100 words)
- **Sources**: Where the information came from (Wikipedia, web search)
- **Tools**: Which search tools were used
- **Number of sources**: How many sources were consulted
- **Word count**: Length of the summary

## Features

- **Multiple AI Models**: Choose between Google Gemini, OpenAI GPT, or Anthropic Claude
- **Smart Search**: Uses Wikipedia + DuckDuckGo for comprehensive results
- **Professional Output**: Well-structured summaries with sources
- **Easy Setup**: Just add your API key and run!

## Troubleshooting

**Can't install packages?**
- Run: `pip install -r requirements.txt`

**API key errors?** 
- Check your `.env` file exists and has the right key
- Make sure no extra spaces around the `=` sign

**No results?**
- Try a different question
- Check your internet connection

**Still stuck?**
- Open an issue on [GitHub](https://github.com/PixelAlgorithm/research-agent/issues)

## Choosing Your AI Model

In `main.py`, uncomment the model you want to use:

```python
# Google Gemini (Default)
llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash")

# OpenAI GPT
# llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

# Anthropic Claude  
# llm = ChatAnthropic(model="claude-3", temperature=0)
```

**Recommendations:**
- **Beginners**: Start with Google Gemini (free tier)
- **Advanced users**: Try OpenAI GPT-4 for best results
- **Privacy-focused**: Use Anthropic Claude

## What's Inside

- **LangChain**: AI agent framework
- **Multiple AI Models**: Google Gemini, OpenAI GPT, Anthropic Claude
- **Search Tools**: DuckDuckGo + Wikipedia
- **Smart Output**: Structured results with sources

## Contributing

Found a bug? Want to add features? 
- Fork the repo
- Make your changes  
- Submit a pull request

## License

Open source - use it however you want!

---

**Made by PixelAlgorithm** 🤖  
**Happy researching!** 🔍📚
