
# GEO Pulse

### AI Search Visibility & GEO Intelligence Platform

![Python](https://img.shields.io/badge/Python-3.12-3776AB)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-FF4B4B)
![Pandas](https://img.shields.io/badge/Pandas-Analytics-150458)
![Plotly](https://img.shields.io/badge/Plotly-Visualization-3F4F75)
![Version](https://img.shields.io/badge/Version-0.1-14B8A6)

[![Live Demo](https://img.shields.io/badge/Launch_Live_Demo-Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://geo-pulse-anandhu.streamlit.app/)

**[Explore the live interactive dashboard](https://geo-pulse-anandhu.streamlit.app/)**


## Project Overview

GEO Pulse is an AI search visibility and Generative Engine 
Optimization (GEO) intelligence platform designed to help 
marketers understand how brands are represented across 
generative AI platforms.

The application transforms manually collected AI responses 
into actionable insights through brand visibility analysis, 
competitive benchmarking, sentiment analysis, citation 
intelligence and historical performance tracking.

GEO Pulse currently supports research across ChatGPT and Claude.

## The Business Problem

As consumers increasingly use generative AI platforms for 
product discovery, recommendations and purchase decisions, 
traditional SEO metrics alone may not fully capture a brand's 
visibility.

Marketers need to understand:

- Which brands appear in AI-generated recommendations?
- How frequently are competitors mentioned?
- Which brands appear first in AI responses?
- How positively or negatively are brands represented?
- Which websites and publishers are cited?
- How does brand visibility evolve over time?

GEO Pulse provides a structured research environment for 
investigating these questions.

## Key Features

| Feature | Description |
|---|---|
| Executive Overview | Centralized visibility metrics and research insights |
| Brand Visibility | Brand mentions, visibility rate, share of voice and average position |
| Platform Comparison | Comparative analysis across ChatGPT and Claude |
| Source Intelligence | Citation frequency, referenced domains and publisher visibility |
| Sentiment Analysis | Brand-associated positive, neutral and negative sentiment |
| Historical Trends | Changes in brand visibility and positioning over time |
| Prompt Library | Organize and reuse research prompts by category |
| Response Collection | Manually collect AI responses and source references |
| Research Projects | Manage independent research datasets |
| Brand Settings | Configure brands, aliases and tracking keywords |

## Dashboard Preview

The following screenshots showcase GEO Pulse using its 
synthetic demonstration dataset.

### Executive Overview

A consolidated view of AI search visibility, brand 
performance and competitive intelligence.

![GEO Pulse Executive Overview](screenshots/overview.png)

### Brand Visibility

Analyze brand mentions, visibility rates, share of voice 
and average appearance position across collected AI responses.

![Brand Visibility Dashboard](screenshots/brand-visibility.png)

### Platform Comparison

Compare brand representation and visibility across 
ChatGPT and Claude.

![AI Platform Comparison](screenshots/platform-comparison.png)

### Source & Citation Intelligence

Identify frequently referenced websites, publisher 
citation share and cross-platform source patterns.

![Source Intelligence Dashboard](screenshots/source-intelligence.png)

### Sentiment Analysis

Explore positive, neutral and negative brand-associated 
sentiment across collected responses.

![Brand Sentiment Analysis](screenshots/sentiment-analysis.png)

### Historical Trends

Track changes in brand visibility, mention frequency 
and average appearance position over time.

![Historical Performance Trends](screenshots/historical-trends.png)

> All screenshots use synthetic demonstration data and 
> do not represent actual market research findings.


## Analytics Methodology

### Brand Visibility

The percentage of collected responses containing at least 
one detected mention of a tracked brand.

Visibility (%) = Responses mentioning brand / Total responses × 100

### Share of Voice

The proportion of detected mentions attributed to a brand 
relative to all tracked brand mentions.

Share of Voice (%) = Brand mentions / Total tracked mentions × 100

### Average Position

The average order in which a brand first appears relative 
to other detected brands within individual AI responses.

A lower average position indicates earlier appearance 
within the collected responses.

This metric is not a traditional search engine ranking.

### Sentiment Analysis

GEO Pulse uses VADER sentiment analysis to evaluate the 
textual context associated with detected brands.

Sentiment is classified as:

- Positive: compound score greater than or equal to 0.05
- Neutral: compound score between -0.05 and 0.05
- Negative: compound score less than or equal to -0.05

### Citation Intelligence

Source URLs are extracted from collected source references 
and analyzed by domain, citation frequency and AI platform.

Citation metrics depend on the references supplied during 
manual response collection.

## Technical Architecture

GEO Pulse uses a modular Python architecture that separates 
the analytics engine, interface components, data management 
and workspace configuration.

### Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application and analytics logic |
| Streamlit | Interactive web application |
| Pandas | Data processing and aggregation |
| Plotly | Interactive charts and visualization |
| VADER | Lexicon-based sentiment analysis |
| Regular Expressions | Brand detection and text processing |
| CSV and JSON | Research data and configuration storage |
| Git and GitHub | Version control and source code management |

### Project Structure

```text
geo-pulse/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── .streamlit/
│   └── config.toml
├── src/
│   ├── brand_analysis.py
│   ├── chart_styles.py
│   ├── context_analysis.py
│   ├── demo_data.py
│   ├── filter_controls.py
│   ├── filters.py
│   ├── metrics.py
│   ├── project_manager.py
│   ├── prompt_manager.py
│   ├── sentiment_analysis.py
│   ├── source_analysis.py
│   ├── styles.py
│   ├── text_cleaning.py
│   ├── validation.py
│   └── workspace_manager.py
└── views/
    ├── overview.py
    ├── brand_visibility.py
    ├── platform_comparison.py
    ├── source_intelligence.py
    ├── sentiment.py
    ├── historical_trends.py
    ├── collect_responses.py
    ├── brand_settings.py
    ├── project_management.py
    └── prompt_library.py
```

## Research Workflow

1. Create a research project.
2. Configure tracked brands and their aliases.
3. Build a library of relevant research prompts.
4. Collect AI responses and their source references.
5. Analyze visibility, positioning, sentiment and citations.
6. Compare platform performance and historical trends.
7. Export supported research data for further analysis.

## Demonstration Dataset

GEO Pulse includes a reproducible synthetic demonstration 
dataset for exploring its analytical capabilities.

| Attribute | Value |
|---|---:|
| Sample responses | 60 |
| Fictional brands | 5 |
| AI platforms | 2 |
| Research prompts | 6 |
| Collection dates | 5 |
| Illustrative source references | 120 |

The demonstration responses, brands and citations are 
illustrative. They do not represent actual AI-generated 
market research or real-world brand performance.

## Installation

Python 3.12 is recommended.

### Clone the repository

```bash
git clone https://github.com/anandhugirijan/geo-pulse.git
cd geo-pulse
```

### Create a virtual environment

```bash
python -m venv .venv
```

Activate on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Activate on macOS or Linux:

```bash
source .venv/bin/activate
```

### Install dependencies

```bash
python -m pip install -r requirements.txt
```

### Launch the application

```bash
python -m streamlit run app.py --server.address localhost
```

On first launch, select Explore Demo Project or create 
an independent research project.

## Operating Modes

### Local Mode

Research projects are stored locally using CSV and JSON 
files. This mode is intended for individual research use.

### Public Demo Mode

Public demo mode creates temporary session-specific 
workspaces, allowing visitors to explore the application 
without sharing research files with other sessions.

To enable demo mode in Windows PowerShell:

```powershell
$env:GEO_PULSE_DEMO_MODE = "true"
python -m streamlit run app.py --server.address localhost
```

On macOS or Linux:

```bash
GEO_PULSE_DEMO_MODE=true python -m streamlit run app.py --server.address localhost
```

Demo session data is temporary and should not be used 
for long-term or sensitive research storage.

## Data Privacy

- Original local research datasets are excluded from Git.
- Environment variables and secret configuration files 
  are excluded from the repository.
- Public demo workspaces are separated by session.
- The application does not require paid AI APIs.
- The published demonstration dataset is synthetic.

## Quality Assurance

The application has undergone local testing covering:

- Python syntax and import validation
- Ruff code quality checks
- Brand detection and alias matching
- Analytics calculation verification
- Sentiment and citation analysis
- Fresh-install initialization
- Empty dataset and input validation
- Dynamic research filtering
- Independent visitor workspace testing
- Dashboard regression testing

## Limitations

- AI responses and source references are collected manually.
- Results depend on the quality and size of the research sample.
- Brand detection uses keyword matching and contextual heuristics.
- Sentiment analysis is lexicon-based and may not fully capture 
  sarcasm, complex comparisons or contextual ambiguity.
- Average position measures brand appearance order rather than 
  conventional search rankings.
- AI-generated responses may vary across sessions, prompts 
  and collection dates.
- The current version is a research prototype rather than 
  a production-grade multi-user SaaS platform.

## Future Roadmap

- Additional generative AI platforms
- Automated response collection through supported APIs
- Advanced semantic brand detection
- Context-aware sentiment analysis
- Scheduled visibility monitoring
- Expanded competitive benchmarking
- Automated GEO research reports

## Author

**Anandhu Girijan**

Digital Marketing graduate with interests in Generative 
Engine Optimization, AI search intelligence, SEO, marketing 
analytics and data-driven digital strategy.

GEO Pulse is an independent portfolio project combining 
digital marketing research with Python-based analytics 
and interactive data visualization.

[GitHub Profile](https://github.com/anandhugirijan)

---

**GEO Pulse | Version 0.1**
