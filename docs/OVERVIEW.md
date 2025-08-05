# WebSnap - Quick Architecture Overview

WebSnap is built with a simple, modular architecture:

## Core Flow
1. **User Input** → Enter URL in web interface
2. **Content Fetch** → Download HTML (with optional JavaScript rendering)
3. **Asset Discovery** → Parse HTML to find all linked resources
4. **Asset Download** → Download CSS, JS, images, fonts, etc.
5. **ZIP Creation** → Package everything into organized archive

## Key Components

- **Flask Web Server**: Provides the user interface
- **HTTP Client**: Downloads web content and assets
- **Selenium Renderer**: Handles JavaScript-heavy sites (optional)
- **Content Parser**: Extracts assets and metadata from HTML
- **ZIP Creator**: Organizes and packages the final download

## When to Use Selenium
Enable "Advanced Rendering" for:
- Single-page applications (React, Vue, Angular)
- Sites with dynamic content loading
- JavaScript-heavy websites

For complete technical details, see [ARCHITECTURE.md](ARCHITECTURE.md).