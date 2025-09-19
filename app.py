import streamlit as st
import pandas as pd
import PyPDF2
import io
import re
import requests
import json
from typing import Dict, List, Any, Optional
import numpy as np

# Configure Streamlit page
st.set_page_config(
    page_title="Financial Docs Q&A Assistant",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

class DocumentProcessor:
    """Handles processing of PDF and Excel financial documents"""
    
    def __init__(self):
        self.financial_keywords = [
            'revenue', 'income', 'sales', 'profit', 'loss', 'expenses', 'cost',
            'assets', 'liabilities', 'equity', 'cash flow', 'ebitda', 'gross',
            'net', 'operating', 'total', 'balance', 'sheet', 'statement'
        ]
    
    def extract_pdf_text(self, pdf_file) -> str:
        """Extract text from PDF file"""
        try:
            pdf_reader = PyPDF2.PdfReader(pdf_file)
            text = ""
            for page in pdf_reader.pages:
                text += page.extract_text() + "\n"
            return text
        except Exception as e:
            st.error(f"Error reading PDF: {str(e)}")
            return ""
    
    def extract_excel_data(self, excel_file) -> Dict[str, pd.DataFrame]:
        """Extract data from Excel file"""
        try:
            # Read all sheets
            excel_data = pd.read_excel(excel_file, sheet_name=None)
            return excel_data
        except Exception as e:
            st.error(f"Error reading Excel: {str(e)}")
            return {}
    
    def extract_financial_metrics(self, text: str) -> Dict[str, Any]:
        """Extract financial metrics from text using regex patterns"""
        metrics = {}
        
        # Common financial patterns
        patterns = {
            'revenue': r'(?:revenue|sales|total\s+revenue)\s*[:$]?\s*(\$?[\d,]+\.?\d*)',
            'net_income': r'(?:net\s+income|net\s+profit|net\s+earnings)\s*[:$]?\s*(\$?[\d,]+\.?\d*)',
            'gross_profit': r'(?:gross\s+profit|gross\s+income)\s*[:$]?\s*(\$?[\d,]+\.?\d*)',
            'total_assets': r'(?:total\s+assets)\s*[:$]?\s*(\$?[\d,]+\.?\d*)',
            'total_liabilities': r'(?:total\s+liabilities)\s*[:$]?\s*(\$?[\d,]+\.?\d*)',
            'operating_expenses': r'(?:operating\s+expenses|operating\s+costs)\s*[:$]?\s*(\$?[\d,]+\.?\d*)'
        }
        
        for metric, pattern in patterns.items():
            matches = re.findall(pattern, text, re.IGNORECASE)
            if matches:
                # Clean and convert to numeric
                value = matches[0].replace('$', '').replace(',', '')
                try:
                    metrics[metric] = float(value)
                except ValueError:
                    metrics[metric] = value
        
        return metrics

class OllamaClient:
    """Client for interacting with Ollama API"""
    
    def __init__(self, base_url: str = "http://localhost:11434"):
        self.base_url = base_url
        self.model = "llama2"  # Default model
    
    def is_available(self) -> bool:
        """Check if Ollama is running"""
        try:
            response = requests.get(f"{self.base_url}/api/tags", timeout=5)
            return response.status_code == 200
        except:
            return False
    
    def get_available_models(self) -> List[str]:
        """Get list of available models"""
        try:
            response = requests.get(f"{self.base_url}/api/tags")
            if response.status_code == 200:
                models = response.json().get('models', [])
                return [model['name'] for model in models]
        except:
            pass
        return []
    
    def generate_response(self, prompt: str, context: str = "") -> str:
        """Generate response using Ollama"""
        try:
            full_prompt = f"""You are a financial document analysis assistant. Based on the following financial document content, please answer the user's question accurately and concisely.

Document Content:
{context}

User Question: {prompt}

Please provide a clear, factual answer based only on the information available in the document. If the information is not available, please state that clearly."""

            payload = {
                "model": self.model,
                "prompt": full_prompt,
                "stream": False
            }
            
            response = requests.post(
                f"{self.base_url}/api/generate",
                json=payload,
                timeout=30
            )
            
            if response.status_code == 200:
                return response.json().get('response', 'No response generated')
            else:
                return f"Error: {response.status_code} - {response.text}"
                
        except Exception as e:
            return f"Error generating response: {str(e)}"

def main():
    st.title("📊 Financial Document Q&A Assistant")
    st.markdown("Upload financial documents (PDF or Excel) and ask questions about the data using natural language.")
    
    # Initialize session state
    if 'document_content' not in st.session_state:
        st.session_state.document_content = ""
    if 'financial_metrics' not in st.session_state:
        st.session_state.financial_metrics = {}
    if 'chat_history' not in st.session_state:
        st.session_state.chat_history = []
    
    # Initialize processors
    doc_processor = DocumentProcessor()
    ollama_client = OllamaClient()
    
    # Sidebar for configuration
    with st.sidebar:
        st.header("Configuration")
        
        # Check Ollama status
        if ollama_client.is_available():
            st.success("✅ Ollama is running")
            available_models = ollama_client.get_available_models()
            if available_models:
                selected_model = st.selectbox("Select Model", available_models)
                ollama_client.model = selected_model
            else:
                st.warning("No models found. Please install a model using: `ollama pull llama2`")
        else:
            st.error("❌ Ollama is not running. Please start Ollama service.")
            st.markdown("To install and start Ollama:")
            st.code("# Install Ollama\ncurl -fsSL https://ollama.ai/install.sh | sh\n\n# Pull a model\nollama pull llama2\n\n# Start Ollama (if not auto-started)\nollama serve")
        
        st.markdown("---")
        
        # Document upload
        st.header("Document Upload")
        uploaded_file = st.file_uploader(
            "Choose a financial document",
            type=['pdf', 'xlsx', 'xls'],
            help="Upload PDF or Excel files containing financial statements"
        )
        
        if uploaded_file is not None:
            with st.spinner("Processing document..."):
                if uploaded_file.type == "application/pdf":
                    content = doc_processor.extract_pdf_text(uploaded_file)
                    st.session_state.document_content = content
                    st.session_state.financial_metrics = doc_processor.extract_financial_metrics(content)
                    
                elif uploaded_file.type in ["application/vnd.openxmlformats-officedocument.spreadsheetml.sheet", "application/vnd.ms-excel"]:
                    excel_data = doc_processor.extract_excel_data(uploaded_file)
                    # Convert Excel data to text for processing
                    content = ""
                    for sheet_name, df in excel_data.items():
                        content += f"\n--- Sheet: {sheet_name} ---\n"
                        content += df.to_string()
                    
                    st.session_state.document_content = content
                    st.session_state.financial_metrics = doc_processor.extract_financial_metrics(content)
            
            st.success("✅ Document processed successfully!")
            
            # Display extracted metrics
            if st.session_state.financial_metrics:
                st.subheader("Extracted Financial Metrics")
                for metric, value in st.session_state.financial_metrics.items():
                    st.metric(metric.replace('_', ' ').title(), f"${value:,.2f}" if isinstance(value, (int, float)) else value)
    
    # Main content area
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.header("💬 Ask Questions About Your Financial Document")
        
        # Chat interface
        if st.session_state.document_content:
            # Display chat history
            for i, (question, answer) in enumerate(st.session_state.chat_history):
                with st.container():
                    st.markdown(f"**You:** {question}")
                    st.markdown(f"**Assistant:** {answer}")
                    st.markdown("---")
            
            # Question input
            user_question = st.text_input(
                "Ask a question about the financial document:",
                placeholder="e.g., What was the total revenue last year?",
                key="question_input"
            )
            
            col_ask, col_clear = st.columns([1, 1])
            
            with col_ask:
                if st.button("Ask Question", type="primary"):
                    if user_question and ollama_client.is_available():
                        with st.spinner("Generating response..."):
                            response = ollama_client.generate_response(
                                user_question, 
                                st.session_state.document_content
                            )
                            st.session_state.chat_history.append((user_question, response))
                            st.rerun()
                    elif not ollama_client.is_available():
                        st.error("Ollama is not available. Please check the sidebar for setup instructions.")
                    else:
                        st.warning("Please enter a question.")
            
            with col_clear:
                if st.button("Clear Chat"):
                    st.session_state.chat_history = []
                    st.rerun()
        
        else:
            st.info("👈 Please upload a financial document to get started.")
            
            # Sample questions
            st.subheader("Sample Questions You Can Ask:")
            sample_questions = [
                "What was the total revenue for the current year?",
                "What are the main operating expenses?",
                "What is the net profit margin?",
                "How much cash flow was generated from operations?",
                "What are the total assets and liabilities?",
                "What was the year-over-year growth in revenue?"
            ]
            
            for question in sample_questions:
                st.markdown(f"• {question}")
    
    with col2:
        st.header("📋 Document Summary")
        
        if st.session_state.document_content:
            # Document info
            st.subheader("Document Information")
            st.write(f"**Content Length:** {len(st.session_state.document_content)} characters")
            
            # Quick stats
            if st.session_state.financial_metrics:
                st.subheader("Quick Financial Overview")
                metrics_df = pd.DataFrame(
                    list(st.session_state.financial_metrics.items()),
                    columns=['Metric', 'Value']
                )
                st.dataframe(metrics_df, use_container_width=True)
            
            # Document preview
            st.subheader("Document Preview")
            preview_text = st.session_state.document_content[:500] + "..." if len(st.session_state.document_content) > 500 else st.session_state.document_content
            st.text_area("Content Preview", preview_text, height=200, disabled=True)
        
        else:
            st.info("Upload a document to see summary information.")

if __name__ == "__main__":
    main()
