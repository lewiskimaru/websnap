# WebSnap - Architecture Documentation

## Overview

This document explains how WebSnap works internally, including component interactions and data flow.

```
┌───────────────────────────────────────────────────────────────────┐
│                         WebSnap Application                        │
└───────────────────────────────────────────────────────────────────┘
                                  │
                                  ▼
┌───────────────────────────────────────────────────────────────────┐
│                           Flask Web Server                         │
└───────────────────────────────────────────────────────────────────┘
                                  │
                                  ▼
┌───────────────────────────────────────────────────────────────────┐
│                      Extraction Core Processes                     │
├───────────────┬──────────────────┬──────────────────┬─────────────┤
│  HTTP Client  │ Selenium Renderer │  Content Parser  │ Asset Saver │
│ (requests)    │ (WebDriver)       │ (BeautifulSoup)  │ (Zip)       │
└───────────────┴──────────────────┴──────────────────┴─────────────┘
```

## Data Flow

```
┌──────────┐    URL     ┌──────────┐  HTML Content  ┌──────────────┐
│  User    │───────────▶│ Extractor│───────────────▶│ HTML Parser  │
└──────────┘            └──────────┘                └──────────────┘
                             │                             │
                   Rendering │                             │ Asset URLs
                     option  │                             │
                             ▼                             ▼
                      ┌──────────┐                  ┌──────────────┐
                      │ Selenium │                  │ Asset        │
                      │ WebDriver│                  │ Downloader   │
                      └──────────┘                  └──────────────┘
                             │                             │
                     Rendered│                      Assets │
                       HTML  │                             │
                             ▼                             ▼
                      ┌──────────────────────────────────────────┐
                      │            Zip File Creator              │
                      └──────────────────────────────────────────┘
                                          │
                                          ▼
                      ┌──────────────────────────────────────────┐
                      │      File Download Response to User      │
                      └──────────────────────────────────────────┘
```

## Core Components

### 1. Flask Web Server
- Provides the web interface
- Handles HTTP requests and responses
- Serves the main application at `app.py`

### 2. HTTP Client (Requests)
- Fetches website content via HTTP
- Handles cookies, headers, and retries
- Downloads individual assets

### 3. Selenium Renderer (Optional)
- Renders JavaScript-heavy websites
- Uses headless Chrome WebDriver
- Handles dynamic content and lazy loading

### 4. Content Parser
- Analyzes HTML with BeautifulSoup
- Extracts asset URLs and metadata
- Identifies page structure and components

### 5. Asset Downloader
- Downloads all discovered assets
- Handles different file types
- Manages concurrent downloads

### 6. ZIP File Creator
- Organizes assets into folders
- Creates downloadable archive
- Adds metadata and documentation

## Process Flow

1. **URL Submission**: User enters URL and selects options
2. **Content Fetch**: HTML retrieved (with or without Selenium)
3. **Asset Discovery**: Parse HTML to find all linked resources
4. **Asset Download**: Download all assets concurrently
5. **Organization**: Structure files in organized folders
6. **ZIP Creation**: Package everything into downloadable archive

## Common Issues

### WebDriver Problems
- Chrome WebDriver initialization failures
- Architecture mismatches
- Permission issues

### CDN Challenges
- Dynamic URLs with transformation parameters
- 404 errors on processed image URLs
- Access restrictions on theme resources

### Anti-Scraping
- 403 Forbidden responses
- Rate limiting
- Bot detection

## Dependencies

- **Flask**: Web framework
- **Requests**: HTTP client
- **BeautifulSoup**: HTML parsing
- **Selenium**: Browser automation
- **Chrome WebDriver**: JavaScript rendering