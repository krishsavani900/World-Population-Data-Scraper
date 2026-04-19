# 🌍 World Population Data Scraper

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.7+](https://img.shields.io/badge/python-3.7+-blue.svg)](https://www.python.org/downloads/)
[![Code style: PEP 8](https://img.shields.io/badge/code%20style-pep8-green.svg)](https://pep8.org/)

A professional Python web scraping project that collects, cleans, and analyzes world population data from **Worldometers.info**. This beginner-friendly project demonstrates a complete data pipeline: web scraping → data cleaning → analysis → report generation.

---

## 📋 Table of Contents

- [Project Description](#-project-description)
- [Features](#-features)
- [Data Collected](#-data-collected)
- [Installation](#-installation)
- [Usage](#-usage)
- [Output Files](#-output-files)
- [Project Structure](#-project-structure)
- [Libraries Used](#-libraries-used)
- [Skills Demonstrated](#-skills-demonstrated)
- [Error Handling](#-error-handling)
- [Troubleshooting](#-troubleshooting)
- [Contributing](#-contributing)
- [License](#-license)
- [Author](#-author)

---

## 📊 Project Description

This project demonstrates a complete data pipeline workflow:

1. **Web Scraping**: Fetches live population data from worldometers.info
2. **Data Extraction**: Parses HTML tables and extracts structured data
3. **Data Cleaning**: Removes formatting, handles missing values, converts types
4. **Data Analysis**: Generates insights and statistical reports
5. **Data Export**: Saves data in multiple formats (CSV & JSON)

The code is heavily commented to help beginners understand every step of the process.

---

## ✨ Features

- ✅ Scrapes real-time population data from Worldometers
- ✅ Exports data to both CSV (Excel-compatible) and JSON formats
- ✅ Comprehensive statistical analysis with pandas
- ✅ Generates detailed text reports with Top 10 lists
- ✅ Full error handling for network, parsing, and file operations
- ✅ Master script to run entire pipeline with one command
- ✅ Detailed comments explaining every line of code
- ✅ Cross-platform (Windows, macOS, Linux)

---

## 📊 Data Collected

For each country/territory, the scraper extracts:

| Column | Description |
|--------|-------------|
| **Country Name** | Official country/territory name |
| **Population 2024** | Current year population count |
| **Yearly Change %** | Annual population growth rate |
| **Net Change** | Total population change per year |
| **Density per km²** | Population density (people/km²) |
| **Land Area km²** | Total land area of the country |
| **Migrants** | Net migration numbers |
| **World Share %** | Country's share of world population |

**Total**: ~234 countries/territories scraped per run

---

## 🛠️ Installation

### Prerequisites

- **Python 3.7 or higher**
- **pip** (Python package manager)
- **Internet connection** (required for scraping)

### Step 1: Clone or Download

```bash
# If cloning from GitHub
git clone https://github.com/YOUR_USERNAME/world-population-data-scraper.git
cd world-population-data-scraper

# Or navigate to existing folder
cd D:\World_Population_Data_Scraper
```

### Step 2: Install Dependencies

```bash
pip install -r requirements.txt
```

This installs:
- `requests` - HTTP library for fetching web pages
- `beautifulsoup4` - HTML parsing and data extraction
- `pandas` - Data analysis and manipulation
- `lxml` - Fast XML/HTML parser backend

---

## 🚀 Usage

### Option 1: Run Complete Pipeline (Recommended)

```bash
python run.py
```

This automatically:
1. Scrapes data from the website
2. Saves to CSV and JSON formats
3. Runs statistical analysis
4. Generates a detailed report

**Total time**: ~4-5 seconds

### Option 2: Run Components Separately

```bash
# Run scraper only (creates CSV and JSON)
python scraper.py

# Run analysis only (requires CSV from scraper)
python analysis.py
```

### Windows Quick Start

```cmd
# Open Command Prompt (Win + R, type: cmd)
cd D:\World_Population_Data_Scraper
py -m pip install -r requirements.txt
py run.py
```

---

## 📁 Output Files

After running, you'll get these files:

| File | Format | Description |
|------|--------|-------------|
| `population_data.csv` | CSV | Spreadsheet format (open in Excel) |
| `population_data.json` | JSON | Web application format |
| `report.txt` | Text | Analysis report with statistics |

### Sample Output (CSV)

```csv
Country Name,Population 2024,Yearly Change %,Net Change,Density per km2,...
India,1417173173,0.81,11496387,464.7,...
China,1425887337,0.26,3705143,152.1,...
```

### Sample Output (Report)

```
======================================================================
WORLD POPULATION DATA ANALYSIS REPORT
======================================================================

1. TOP 10 MOST POPULATED COUNTRIES (2024)
----------------------------------------------------------------------
    1. India                          - 1,417,173,173 people
    2. China                          - 1,425,887,337 people
    3. United States                  -   346,663,857 people
    ...

5. BASIC STATISTICS - WORLD POPULATION
----------------------------------------------------------------------
    Total World Population:         8,045,312,000
    Average Population per Country:    34,383,000
    Median Population:                10,500,000
```

---

## 📂 Project Structure

```
world-population-data-scraper/
├── .github/
│   └── ISSUE_TEMPLATE/       # GitHub issue templates
├── .gitignore                # Git ignore rules
├── requirements.txt          # Python dependencies
├── run.py                    # Master script (run this!)
├── scraper.py                # Web scraping logic
├── analysis.py               # Data analysis logic
├── population_data.csv       # Output: CSV data
├── population_data.json      # Output: JSON data
├── report.txt                # Output: Analysis report
├── README.md                 # This file
├── LICENSE                   # MIT License
└── CONTRIBUTING.md           # Contribution guidelines
```

### File Descriptions

| File | Purpose |
|------|---------|
| `run.py` | Master orchestrator - runs scraper then analysis |
| `scraper.py` | Fetches and parses Worldometers data |
| `analysis.py` | Generates statistics and Top 10 lists |
| `requirements.txt` | Lists required Python packages |
| `README.md` | Project documentation |
| `LICENSE` | MIT open-source license |

---

## 📚 Libraries Used

| Library | Version | Purpose |
|---------|---------|---------|
| **requests** | 2.31.0 | Fetches web pages via HTTP |
| **beautifulsoup4** | 4.12.2 | Parses HTML, extracts table data |
| **pandas** | 2.0.3 | DataFrames, sorting, statistics |
| **lxml** | 4.9.3 | Fast HTML/XML parser backend |

---

## 💡 Skills Demonstrated

This project showcases professional data engineering skills:

- ✅ **Web Scraping**: BeautifulSoup, HTTP requests, HTML parsing
- ✅ **Data Extraction**: Table parsing, column mapping, data cleaning
- ✅ **Data Cleaning**: Format removal, type conversion, null handling
- ✅ **Pandas Analysis**: DataFrames, aggregation, statistics
- ✅ **File I/O**: CSV writing, JSON serialization
- ✅ **Error Handling**: Try-except blocks, graceful failures
- ✅ **Code Documentation**: Detailed comments, docstrings
- ✅ **Process Orchestration**: Subprocess management, timing

---

## 🐛 Error Handling

The project handles common errors gracefully:

| Error Type | Handling |
|------------|----------|
| **Network errors** | Connection timeout, retry messages |
| **Parsing errors** | Missing tables, invalid HTML |
| **File errors** | Missing input files, write permissions |
| **Data errors** | Missing values, type conversion failures |

All errors display user-friendly messages explaining what went wrong and how to fix it.

---

## 🔧 Troubleshooting

### "Module not found" error
```bash
# Install dependencies
pip install -r requirements.txt
```

### "Connection timeout" error
- Check your internet connection
- The website might be temporarily unavailable
- Try again in a few minutes

### "FileNotFoundError: population_data.csv"
```bash
# Run scraper first
python scraper.py
# Then run analysis
python analysis.py
```

### "py is not recognized" (Windows)
```bash
# Try alternative commands
python run.py
# or
python3 run.py
```

### Slow scraping (>30 seconds)
- Check your internet speed
- The website may be experiencing high traffic
- Try running at a different time

---

## 🤝 Contributing

Contributions are welcome! Here's how you can help:

### Reporting Issues
- Use GitHub Issues for bug reports and feature requests
- Include steps to reproduce and expected behavior
- Add environment details (OS, Python version)

### Submitting Changes
1. Fork the repository
2. Create a feature branch
3. Make your changes with clear comments
4. Test the full pipeline
5. Submit a pull request

### Code Style
- Follow PEP 8 guidelines
- Add docstrings to all functions
- Include error handling for external calls
- Test thoroughly before submitting

See [CONTRIBUTING.md](CONTRIBUTING.md) for detailed guidelines.

---

## 📄 License

This project is licensed under the **MIT License** - see the [LICENSE](LICENSE) file for details.

**What this means for you:**
- ✅ Free to use for personal and commercial projects
- ✅ Free to modify and distribute
- ✅ Just include the original license and copyright notice

---

## 📝 Author

**Krish Savani**
- Aspiring Data Professional
- Focus: Web Scraping | Data Analysis | Python Development

---

## 🔗 Data Source

- **Website**: [Worldometers - Population by Country](https://www.worldometers.info/world-population/population-by-country/)
- **Data Type**: World population statistics by country/territory

---

## ⚠️ Important Notes

1. **Web Scraping Etiquette**: This scraper includes browser headers and respects the website
2. **Data Currency**: Population data updates regularly; results may vary between runs
3. **Internet Required**: Active connection needed for scraping
4. **Terms of Service**: Ensure you have permission to scrape target websites
5. **Educational Use**: This project is for learning purposes

---

## 📞 Support

If you have questions or need help:

1. Read this README thoroughly
2. Check the [Troubleshooting](#-troubleshooting) section
3. Review comments in the Python source files
4. Open a GitHub Issue

---

**Happy Data Scraping! 🚀**

*Last updated: April 2026*
