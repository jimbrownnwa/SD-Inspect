# SD Inspect - Web Scraping System

A Python-based web scraping system for collecting and analyzing business information from web sources, with automated data processing and Google Sheets integration.

## Project Overview

SD Inspect is designed to scrape business information from various web sources, process the collected data, and automatically update Google Sheets with the results. The system includes scheduling capabilities, robust logging, and comprehensive error handling to ensure reliable automated operation.

### Key Features

- **Web Scraping**: Automated data collection from multiple web sources
- **Data Processing**: Clean and validate scraped business information
- **Google Sheets Integration**: Automatic updates to spreadsheets via Google Sheets API
- **Scheduled Operations**: Configurable timing for automated scraping runs
- **Comprehensive Logging**: Detailed logging with rotating file handlers
- **Development Tools**: Code quality tools, testing framework, and development scripts

## Technology Stack

- **Python**: 3.9+ (Tested with 3.13.5)
- **Web Scraping**: BeautifulSoup4, Selenium, requests
- **Google Integration**: gspread, google-auth
- **Scheduling**: schedule library
- **Testing**: pytest with coverage reporting
- **Code Quality**: black (formatting), flake8 (linting), pre-commit hooks

## Project Structure

```
SD Inspect/
├── src/
│   └── scraper/           # Main scraper modules
│       ├── __init__.py
│       └── logger.py      # Logging configuration
├── config/                # Configuration files
├── logs/                  # Application logs (auto-generated)
├── data/                  # Scraped data storage
├── tests/                 # Test files
├── scripts/               # Development convenience scripts
│   ├── run_scraper.py     # Run scraper locally
│   └── clear_test_data.py # Clear test data and logs
├── docs/                  # Project documentation
├── requirements.txt       # Python dependencies
├── pyproject.toml         # Tool configurations
├── .flake8               # Flake8 linting configuration
├── .pre-commit-config.yaml # Pre-commit hooks configuration
└── README.md             # This file
```

## Setup and Installation

### Prerequisites

- Python 3.9 or higher
- Git (for version control)
- Google Cloud Platform account (for Google Sheets API)

### Installation Steps

1. **Clone the repository:**
   ```bash
   git clone <repository-url>
   cd "SD Inspect"
   ```

2. **Create and activate a virtual environment:**
   ```bash
   # Windows
   python -m venv venv
   venv\\Scripts\\activate

   # Linux/macOS
   python -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up Google Sheets API (Required for production):**
   - Create a Google Cloud Platform project
   - Enable the Google Sheets API
   - Create service account credentials
   - Download credentials JSON file
   - Place credentials in `config/credentials/` directory
   - Configure Google Sheets access permissions

## Usage

### Development Mode

**Run the scraper locally:**
```bash
# Using Python script
python scripts/run_scraper.py

# Using Windows batch file
run_dev.bat
```

**Clear test data:**
```bash
# Using Python script
python scripts/clear_test_data.py

# Using Windows batch file
clear_data.bat
```

### Code Quality

**Format code with Black:**
```bash
black src/ tests/ scripts/
```

**Lint code with Flake8:**
```bash
flake8 src/ tests/ scripts/
```

**Run tests:**
```bash
pytest
```

### Configuration

1. **Environment Variables**: Create a `.env` file for sensitive configuration
2. **Google API Credentials**: Place service account JSON in `config/credentials/`
3. **Scraping Targets**: Configure target websites and parameters
4. **Scheduling**: Set up automated run intervals

## Development Guidelines

### Code Style

- Use **Black** for code formatting (line length: 88 characters)
- Follow **PEP 8** guidelines enforced by Flake8
- Write comprehensive docstrings for all functions and classes
- Include type hints where applicable

### Testing

- Write unit tests for all new functionality
- Place tests in the `tests/` directory
- Use pytest for test execution
- Aim for good test coverage

### Logging

The project uses a comprehensive logging system:

- **Console Output**: INFO level and above for development
- **File Logging**: DEBUG level with rotating file handlers
- **Log Location**: `logs/` directory (auto-created)
- **Log Rotation**: 10MB max file size, 5 backup files

### Version Control

- Use meaningful commit messages
- Follow conventional commit format where possible
- Pre-commit hooks ensure code quality before commits

## Troubleshooting

### Common Issues

1. **Import Errors**: Ensure virtual environment is activated and dependencies are installed
2. **Permission Errors**: Check file permissions for log and data directories
3. **API Limits**: Monitor Google Sheets API rate limits (100 requests/100 seconds)
4. **Scraping Issues**: Respect robots.txt and implement polite delays

### Logging and Debugging

- Check `logs/` directory for detailed error information
- Use development scripts to test functionality
- Enable DEBUG logging for detailed troubleshooting

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes following the code style guidelines
4. Write tests for new functionality
5. Run code quality checks
6. Submit a pull request

## License

[Specify license here]

## Support

For issues and questions:
- Check the logs in `logs/` directory
- Review the troubleshooting section above
- Create an issue in the project repository

---

**Note**: This project is currently in development. The scraper functionality is being implemented in phases. Check the `docs/stories/` directory for detailed development progress and planned features.