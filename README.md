# Financial Document Q&A Assistant

A web application that processes financial documents (PDF and Excel formats) and provides an interactive question-answering system for users to query financial data using natural language.

## Features

- 📄 **Document Processing**: Upload and process PDF and Excel financial documents
- 🤖 **Natural Language Q&A**: Ask questions about financial data in plain English
- 📊 **Financial Metrics Extraction**: Automatically extract key financial metrics
- 💬 **Interactive Chat**: Conversational interface with follow-up questions
- 🎯 **Local Deployment**: Runs entirely on your local machine using Ollama

## Supported Document Types

- Income Statements
- Balance Sheets
- Cash Flow Statements
- Financial Reports (PDF format)
- Excel spreadsheets with financial data

## Prerequisites

1. **Python 3.8 or higher**
2. **Ollama** - For local language model inference

## Installation

### 1. Install Ollama

```bash
# macOS/Linux
curl -fsSL https://ollama.ai/install.sh | sh

# Or visit https://ollama.ai for other installation methods
```

### 2. Pull a Language Model

```bash
# Download a lightweight model (recommended)
ollama pull llama2

# Or try other models like:
# ollama pull mistral
# ollama pull codellama
```

### 3. Start Ollama Service

```bash
ollama serve
```

### 4. Clone and Setup the Application

```bash
# Navigate to the project directory
cd "Financial Document Q&A Assistant"

# Install Python dependencies
pip install -r requirements.txt
```

## Usage

### 1. Start the Application

```bash
streamlit run app.py
```

The application will open in your web browser at `http://localhost:8501`

### 2. Upload a Financial Document

- Use the sidebar to upload a PDF or Excel file
- Supported formats: `.pdf`, `.xlsx`, `.xls`
- The application will automatically process and extract financial metrics

### 3. Ask Questions

Once a document is uploaded, you can ask questions such as:

- "What was the total revenue for the current year?"
- "What are the main operating expenses?"
- "What is the net profit margin?"
- "How much cash flow was generated from operations?"
- "What are the total assets and liabilities?"
- "What was the year-over-year growth in revenue?"

### 4. View Results

- Chat interface shows conversation history
- Sidebar displays extracted financial metrics
- Document summary panel shows key information

## Project Structure

```
Financial Document Q&A Assistant/
├── app.py                 # Main Streamlit application
├── requirements.txt       # Python dependencies
├── README.md             # This file
└── sample_documents/     # Sample financial documents (optional)
```

## Key Components

### DocumentProcessor Class
- Handles PDF text extraction using PyPDF2
- Processes Excel files with pandas
- Extracts financial metrics using regex patterns

### OllamaClient Class
- Manages communication with Ollama API
- Handles model selection and availability checking
- Generates contextual responses based on document content

### Streamlit Interface
- File upload functionality
- Interactive chat interface
- Real-time metric display
- Configuration sidebar

## Troubleshooting

### Ollama Not Running
If you see "❌ Ollama is not running":
1. Make sure Ollama is installed
2. Start the service: `ollama serve`
3. Verify it's running: `curl http://localhost:11434/api/tags`

### No Models Available
If no models are found:
1. Pull a model: `ollama pull llama2`
2. Verify installation: `ollama list`

### Document Processing Errors
- Ensure PDF files are not password-protected
- Check that Excel files are not corrupted
- Verify file formats are supported (.pdf, .xlsx, .xls)

### Performance Issues
- Use lighter models like `llama2` for faster responses
- Consider upgrading hardware for better performance
- Reduce document size if processing is slow

## Dependencies

- **streamlit**: Web application framework
- **PyPDF2**: PDF text extraction
- **pandas**: Excel file processing and data manipulation
- **openpyxl**: Excel file reading
- **requests**: HTTP client for Ollama API
- **numpy**: Numerical computations

## Limitations

- Requires local Ollama installation
- Performance depends on hardware capabilities
- Accuracy depends on document quality and format
- Currently supports English language documents

## Future Enhancements

- Support for more document formats (Word, CSV)
- Advanced financial analysis and visualization
- Multi-language support
- Cloud deployment options
- Integration with financial databases

## License

This project is open source and available under the MIT License.

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## Support

For issues and questions:
1. Check the troubleshooting section
2. Review Ollama documentation
3. Create an issue in the repository
