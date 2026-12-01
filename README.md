# LangChain Multi-Agent Research System

A research assistant that uses a four-stage LangChain pipeline to search the web, extract evidence from reliable sources, write a structured report, and critique the result. It includes a Streamlit interface for running research and downloading reports.

## Features

- Web search through Tavily
- Source reading and text extraction with Trafilatura, Readability, and BeautifulSoup
- AI-generated research reports with introduction, findings, conclusion, and sources
- Constructive critique and a 1–10 quality score
- Interactive Streamlit interface
- Markdown and PDF report downloads

## Pipeline

1. **Search Agent** — searches for recent and detailed information about the topic.
2. **Reader Agent** — scrapes the most relevant pages and extracts usable evidence.
3. **Writer Chain** — turns the gathered evidence into a structured research report.
4. **Critic Chain** — evaluates the report and identifies strengths and areas for improvement.

## Tech Stack

- Python
- LangChain
- OpenAI GPT-4o mini
- Tavily Search API
- Streamlit
- Trafilatura, Readability, BeautifulSoup, and Requests
- ReportLab for PDF export

## Project Structure

```text
Langchain-Multiagent-Research-System/
├── app.py                  # Streamlit web interface
├── main.py                 # Command-line pipeline example
├── requirements.txt        # Python dependencies
└── src/
    ├── agents/agents.py    # Search, reader, writer, and critic definitions
    ├── pipelines/pipeline.py
    └── tools/tools.py      # Tavily search and web scraping tools
```

## Prerequisites

- Python 3.10 or newer
- An OpenAI API key
- A Tavily API key

## Installation

Clone the repository and move into the project directory:

```powershell
git clone https://github.com/shubh12et1062/Langchain-Multiagent-Research-System.git
cd Langchain-Multiagent-Research-System
```

Create and activate a virtual environment:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
pip install reportlab
```

## Configuration

Create a `.env` file in the project root:

```dotenv
OPENAI_API_KEY=your_openai_api_key
TAVILY_API_KEY=your_tavily_api_key
```

Do not commit `.env` or API keys to the repository. The file is excluded by `.gitignore`.

## Usage

### Streamlit application

Start the web interface:

```powershell
streamlit run app.py
```

Open the local URL shown in the terminal, enter a research topic, and run the pipeline. The app displays progress, the final report, and the critic's feedback. Reports can be downloaded as Markdown or PDF.

### Command-line example

Run the included example:

```powershell
python main.py
```

To research another topic, update the `topic` value in `main.py` or call the pipeline from Python:

```python
from src.pipelines.pipeline import run_research_pipeline

results = run_research_pipeline("The future of renewable energy")
print(results["report"])
print(results["feedback"])
```

## Output

The pipeline returns a dictionary containing:

- `search_results` — web search output
- `scraped_content` — evidence extracted from sources
- `report` — final research report
- `feedback` — critic review and score

## Limitations

- Output quality depends on the selected sources and configured LLM.
- Some websites block automated scraping or provide limited content.
- Tavily and OpenAI usage may incur API charges.
- The web application is intended for local use unless secured and deployed appropriately.

## License

This project is licensed under the terms in [LICENSE](LICENSE).

