import streamlit as st
from tempfile import NamedTemporaryFile
import pandas as pd
from backend import (
    CodeUtils, VisualizationHandler, CustomPythonAstREPLTool, ResponseProcessor,
    LLMVisualizer, LLMAgent, DataFrameUtils
)
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()
GOOGLE_API_KEY = os.getenv('GOOGLE_API_KEY')

class DataApp:
    """Main application class that orchestrates all components"""
    
    def __init__(self):
        self.df = None
        self.file_path = None
        self.response_processor = None
        self.analysis_agent = None
        
    def process_uploaded_file(self, file, google_api_key=None):
        """Process the uploaded CSV file and return dataframe and file path."""
        with st.spinner("Loading dataset..."):
            try:
                # Create temporary file
                with NamedTemporaryFile(delete=False) as f:
                    f.write(file.getbuffer())
                    self.file_path = f.name
                
                # Load dataframe with error handling
                try:
                    self.df = pd.read_csv(self.file_path)
                except Exception as e:
                    st.error(f"Error reading CSV file: {str(e)}")
                    st.info("Make sure your file is a valid CSV with proper formatting.")
                    return None
                
                # Initialize components
                self.response_processor = ResponseProcessor(self.df)
                self.analysis_agent = LLMAgent(self.df, self.response_processor, google_api_key)
                
                return self.df
                
            except Exception as e:
                st.error(f"Error processing file: {str(e)}")
                return None
    
    def run(self):
        """Run the main application"""
        # Configure Streamlit page
        st.set_page_config(
            page_icon="🤖", 
            page_title="CSV Data Analyzer",
            initial_sidebar_state="collapsed"  # Minimize sidebar for simpler look
        )
        
        # Main title (simplified)
        st.title(" CSV Data Analyzer")
        st.text("Analyze your CSV data with AI.")
        
        # Setup section in expander for a linear flow
        with st.expander("Setup: API Key and Data Upload"):
            # API Key input
            if GOOGLE_API_KEY:
                st.success("API Key is set.")
                google_api_key = GOOGLE_API_KEY
            else:
                google_api_key = st.text_input("Enter Google API Key", type="password")
            
            # File upload
            uploaded_file = st.file_uploader("Upload CSV file", type=["csv"])
        
        # Initialize or reset session state if needed
        if 'messages' not in st.session_state:
            st.session_state.messages = []
        
        # Process file if uploaded
        if uploaded_file and (self.df is None or uploaded_file.name != getattr(st.session_state, 'last_file', None)):
            self.process_uploaded_file(uploaded_file, google_api_key)
            st.session_state.last_file = uploaded_file.name if self.df is not None else None
            
            # Reset chat history when new file is uploaded
            st.session_state.messages = []
        
        # Setup agent if conditions are met
        if self.df is not None and google_api_key:
            if self.analysis_agent and self.analysis_agent.agent is None:
                # Update API key if changed
                self.analysis_agent.google_api_key = google_api_key
                self.analysis_agent.setup_agent(self.file_path)
        
        # Show dataset overview if dataset is uploaded (simplified display)
        if self.df is not None:
            st.text("Data Preview:")
            st.dataframe(self.df.head())
        
        # Display status information if setup is incomplete (rephrased messages)
        if not uploaded_file and not google_api_key:
            st.info("Upload a CSV file and enter your API key to begin.")
        elif not uploaded_file:
            st.info("Please upload a CSV file to start.")
        elif not google_api_key:
            st.info("Enter your Google API key to analyze the data.")
        
        # Chat messages container
        chat_container = st.container()
        
        with chat_container:
            # Display chat messages
            for message in st.session_state.messages:
                with st.chat_message(message["role"]):
                    st.markdown(message["content"])
        
        # Chat input
        if prompt := st.chat_input("Enter your data question here"):
            # Add user message to chat history
            st.session_state.messages.append({"role": "user", "content": prompt})
            
            # Display user message
            with st.chat_message("user"):
                st.markdown(prompt)
            
            # Display assistant response with validation
            with st.chat_message("assistant"):
                # Check if setup is complete
                if not uploaded_file:
                    response = "No data uploaded yet. Please upload a CSV file and try again."
                    st.text(response)
                    st.session_state.messages.append({"role": "assistant", "content": response})
                
                elif not google_api_key:
                    response = "API key required. Please enter it in the setup section."
                    st.text(response)
                    st.session_state.messages.append({"role": "assistant", "content": response})
                
                elif self.analysis_agent and self.analysis_agent.agent:
                    # Everything is set up - proceed with analysis
                    response = self.analysis_agent.handle_chat_input(prompt)
                    st.session_state.messages.append({"role": "assistant", "content": response})
                
                else:
                    response = "Setup error. Refresh the page or re-upload your file and API key."
                    st.text(response)
                    st.session_state.messages.append({"role": "assistant", "content": response})

# Run the application
if __name__ == "__main__":
    app = DataApp()
    app.run()