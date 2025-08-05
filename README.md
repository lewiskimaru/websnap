# WebSnap

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.7+](https://img.shields.io/badge/python-3.7+-blue.svg)](https://www.python.org/downloads/)

WebSnap is a Python tool that downloads and archives entire websites. Extract HTML, CSS, JavaScript, images, and other assets from any website for offline viewing, analysis, or learning.

## Key Features

- **Complete Website Extraction**: Downloads all assets (HTML, CSS, JS, images, fonts)
- **JavaScript Rendering**: Uses Selenium for modern single-page applications
- **Organized Output**: Creates structured ZIP files with assets organized by type
- **Easy to Use**: Simple web interface - just enter a URL and download

## Use Cases

- **Website Analysis**: Study how websites are built and structured
- **Design Inspiration**: Extract UI components and design patterns
- **Offline Viewing**: Archive websites for offline access
- **Learning**: Understand modern web development techniques
- **Research**: Preserve web content for academic or professional research

## Quick Start

### Prerequisites
- Python 3.7+
- Chrome/Chromium browser (for JavaScript-heavy sites)
- **macOS users**: See [macOS Setup](#macos-setup) section below

### Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/[your-username]/websnap.git
   cd websnap
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

### Usage

1. Start the application:
   ```bash
   python app.py
   ```

2. Open your browser and go to `http://127.0.0.1:5001`

3. Enter the website URL you want to extract

4. For JavaScript-heavy sites, check "Use Advanced Rendering (Selenium)"

5. Click "Extract Website" and download the ZIP file

### Advanced Rendering

Use the Selenium option for:
- Single-page applications (React, Vue, Angular)
- Sites with dynamic content loading
- JavaScript-heavy websites

This renders the page in a headless browser to capture all dynamically loaded content.

## macOS Setup

If you're experiencing ChromeDriver issues on macOS (especially the "Exec format error"), run the automated setup script:

```bash
python setup_macos.py
```

### Manual macOS Setup

If the automated script doesn't work, try these manual steps:

1. **Install ChromeDriver via Homebrew** (recommended):
   ```bash
   brew install chromedriver
   ```

2. **Fix permissions and quarantine**:
   ```bash
   # Find ChromeDriver location
   which chromedriver

   # Fix permissions (replace path with actual ChromeDriver path)
   chmod +x /opt/homebrew/bin/chromedriver

   # Remove quarantine attribute
   xattr -d com.apple.quarantine /opt/homebrew/bin/chromedriver
   ```

3. **Clear webdriver-manager cache**:
   ```bash
   rm -rf ~/.wdm
   ```

4. **Update dependencies**:
   ```bash
   pip install --upgrade selenium webdriver-manager
   ```

### Common macOS Issues

- **"Exec format error"**: Usually caused by architecture mismatch or quarantine attributes
- **"Permission denied"**: ChromeDriver needs execute permissions
- **"chromedriver cannot be opened"**: macOS Gatekeeper blocking unsigned binary

The app includes multiple fallback methods to handle these issues automatically.

## Output Structure

The extracted website is organized in a ZIP file with the following structure:

```
extracted-website/
├── index.html          # Main HTML file
├── assets/
│   ├── css/           # Stylesheets
│   ├── js/            # JavaScript files
│   ├── images/        # Images and media
│   └── fonts/         # Font files
├── metadata.json      # Site metadata
└── README.txt         # Extraction details
```

## Technical Details

WebSnap uses:
- **Flask** for the web interface
- **Requests** for HTTP client functionality
- **Selenium** for JavaScript rendering (optional)
- **BeautifulSoup** for HTML parsing
- **Chrome WebDriver** for browser automation

For detailed architecture information, see [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md).

## Limitations

- Some websites have anti-scraping protection
- Authentication-required content cannot be accessed
- Large websites may timeout
- Some CDN URLs may not download properly

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Author

Created by [Your Name]

## Original Creator

Originally created by Sirio Berati

## Contributing

Contributions are welcome! Please read [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

## License

This project is licensed under the MIT License - see [LICENSE](LICENSE) for details. 
