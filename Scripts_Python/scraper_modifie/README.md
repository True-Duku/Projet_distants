# Data Center Dynamics Scraper

## 🎯 Objective

Automatically collect and structure information on data centers (location, infrastructure, energy consumption, operators, status) 
from [Data Center Dynamics website](https://www.datacenterdynamics.com/en/) to 
build a centralized, accessible database.

---

## 📁 Project Structure

```
dcd_scraper/
├── crawler.py          # RSS feed crawling & article discovery
├── parser.py           # HTML parsing & content extraction
├── extractor.py        # Data field extraction & pattern matching
├── models.py           # Pydantic data schema (validation)
├── main.py             # Orchestration & pipeline execution
├── requirements.txt    # Python dependencies
└── README.md           # This file
```

**Output:**
- `dcd_projects.csv` : Exported data center records

---

## 🏗️ Architecture

### Pipeline Overview

```
1. Crawler (crawler.py)
   ↓ Gets recent articles from RSS feed
   ↓
2. Parser (parser.py)
   ↓ Fetches & parses HTML content
   ↓
3. Extractor (extractor.py)
   ↓ Extracts structured fields via regex patterns
   ↓
4. Validator (models.py)
   ↓ Validates against Pydantic schema
   ↓
5. Output
   ↓ CSV export or database storage
```

### Module Details

#### `crawler.py` - Article Discovery

Fetches recent articles from Data Center Dynamics RSS feed.

**Main function:**
- `get_recent_articles(limit: int = 20)` : Returns list of recent articles with title, URL, and publication date.

**Data source:**
- RSS: `https://www.datacenterdynamics.com/en/rss/`

**Example:**
```python
from crawler import get_recent_articles

articles = get_recent_articles(limit=10)
for item in articles:
    print(f"{item['title']} -> {item['url']}")
```

#### `parser.py` - HTML Parsing

Extracts structured content from article HTML.

**Main function:**
- `fetch_article(url: str)` : Fetches article from URL and extracts title, subtitle, date, body, and raw HTML.

**Returns:**
```python
{
    "title": str,
    "summary": str,
    "date": str,
    "body": str,
    "html": str
}
```

**Example:**
```python
from parser import fetch_article

article = fetch_article("https://example.com/article")
print(article["body"])
```

#### `extractor.py` - Field Extraction

Applies regex patterns to article text to extract and infer data center information.

**Main function:**
- `extract_fields(article: dict)` : Processes article and returns a `DataCenterProject` instance.

**Extraction strategies:**
- **Status detection** : Regex patterns to identify project status (Operating, Proposed, Under Construction, Delayed, Blocked)
- **Power extraction** : Searches for MW capacity mentions
- **Location inference** : Extracts geographic information (address, city, state)
- **Operator identification** : Identifies company names
- **Cooling type** : Detects cooling methods

**Status patterns example:**
```python
STATUS_PATTERNS = {
    "operating": [r"opened", r"launched", r"operational"],
    "proposed": [r"plans to", r"proposed", r"announced"],
    "under construction": [r"under construction", r"being built"],
    "delayed": [r"delayed"],
    "blocked": [r"blocked"]
}
```

#### `models.py` - Data Schema

Defines the `DataCenterProject` Pydantic model with validation rules.

**Main sections:**
- **Overview** : Name, address, city, state, country, operator, status, cost
- **Infrastructure** : Power (MW), type, energy source, cooling, dimensions
- **Power/Project** : Jobs, investors, tenants, energy efficiency metrics (PUE, WUE, CUE)
- **Source** : Article URLs and summaries

**Example:**
```python
from models import DataCenterProject, ProjectStatus

project = DataCenterProject(
    name="Test DC",
    state="CA",
    total_power_mw=100.0,
    status=ProjectStatus.OPERATING
)
print(project.model_dump_json())
```

#### `main.py` - Pipeline Orchestration

Runs the complete pipeline: crawl → parse → extract → validate → export.

**Main function:**
- `run(limit: int = 20)` : Executes full pipeline and returns Pandas DataFrame

**Execution:**
```bash
python main.py
```

**Output:** Saves results to `dcd_projects.csv`

---

## 🚀 Quick Start

### Installation

1. **Clone the repository**
   ```bash
   git clone <repo-url>
   cd data_centers
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r dcd_scraper/requirements.txt
   ```

### Run the Pipeline

```bash
cd dcd_scraper
python main.py
```

This will:
1. Fetch 10 recent articles from Data Center Dynamics
2. Parse each article's HTML content
3. Extract structured data using pattern matching
4. Validate against the Pydantic schema
5. Export results to `dcd_projects.csv`

### Test Individual Components

**Crawl articles:**
```bash
python crawler.py
```

**Parse a single article:**
```python
from parser import fetch_article
article = fetch_article("https://www.datacenterdynamics.com/...")
print(article["body"])
```

**Extract fields from article:**
```python
from extractor import extract_fields
project = extract_fields(article)
print(project.model_dump_json(indent=2))
```

---

## 📊 Available Fields

See the [models.py](./models.py) file for complete field documentation.

**Key fields:**

| Field | Type | Description |
|-------|------|-------------|
| `name` | str | Data center name (required) |
| `state` | str | US state abbreviation |
| `country` | str | Country |
| `total_power_mw` | float | Power capacity in MW |
| `operator` | str | Operating company |
| `status` | ProjectStatus | Operating, Proposed, Under Construction, Delayed, Blocked |
| `operator_pue` | float | Power Usage Effectiveness |
| `direct_jobs_created` | int | Direct jobs created |
| `article_url` | HttpUrl | Source article URL |

---

## ✅ Data Validation

All extracted data is validated using **Pydantic**:
- Type checking (float, int, str, enum)
- Required vs optional fields
- Enum validation for controlled fields
- Automatic whitespace stripping

**Error handling in pipeline:**

```python
for item in articles:
    try:
        project = extract_fields(article)
        results.append(project.dict())
    except Exception as e:
        print(f"Failed: {item['url']}")
        print(e)  # Validation error logged
```

---

### Contribution Workflow

1. **Create a feature branch**
   ```bash
   git checkout -b feature/add-new-source
   ```

2. **Test locally**
   ```bash
   python main.py
   ```

3. **Submit a pull request** with:
   - Clear description of changes
   - Testing results
   - Updated documentation

---

## 🛠️ Roadmap

- [ ] Implement caching to avoid re-processing the same articles
- [ ] Add database backend (SQL, NoSQL or Google Sheets) instead of offline CSvs for centralized storage
- [ ] Improve extraction accuracy (regex or LLM-based)

---