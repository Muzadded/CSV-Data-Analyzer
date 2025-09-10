# CSV Data Analyzer

![CSV Data Analyzer Screenshot](asset/demo.png)

CSV Data Analyzer is a Streamlit-based web application that allows users to upload CSV files and perform data analysis and visualization using natural language queries. Powered by Google's Gemini 1.5 Flash model and LangChain, it provides an intuitive interface for generating insights, statistical summaries, and professional visualizations from tabular data.

## Features

- **CSV File Upload**: Upload CSV files for analysis.
- **Natural Language Queries**: Ask questions about your data in plain English (e.g., "Show me a scatter plot of sales vs profit").
- **AI-Powered Analysis**: Uses Google's Gemini 1.5 Flash model to process queries and generate insights.
- **Professional Visualizations**: Creates high-quality charts using Matplotlib, Seaborn, and Plotly with modern styling.
- **Error Handling**: Robust validation and error messages for data issues, invalid queries, or API problems.
- **Chat Interface**: Interactive chat-based UI for querying data and viewing results.
- **Modular Design**: Separates frontend (`main.py`) and backend (`backend.py`) for maintainability.

## Prerequisites

- Python 3.8 or higher
- A Google Cloud account with the Generative AI API enabled
- A valid Google API key with access to the Gemini 1.5 Flash model

## Installation

1. **Clone the Repository**:
   ```bash
   git clone https://github.com/your-username/data-analyzer.git
   cd data-analyzer
   ```

2. **Set Up a Virtual Environment**:
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

3. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Set Up Environment Variables**:
   Create a `.env` file in the project root with your Google API key:
   ```env
   GOOGLE_API_KEY=your_google_api_key_here
   ```

## Usage

1. **Run the Application**:
   ```bash
   streamlit run main.py
   ```

2. **Access the Web Interface**:
   - Open your browser and navigate to `http://localhost:8501`.
   - In the setup section, upload a CSV file. If the `.env` file is set up, the API key will be automatically loaded; otherwise, enter it manually.
   - View a preview of your data in the main interface.

3. **Query Your Data**:
   - Use the chat input to ask questions like:
     - "What is the average sales by region?"
     - "Show me a bar chart of total profit by category."
   - The app will display analysis results, visualizations, or error messages as appropriate.

## Project Structure

- `main.py`: Handles the Streamlit frontend, user interface, and application flow.
- `backend.py`: Contains backend logic, including LLM integration, data processing, and visualization generation.
- `.env`: Stores the Google API key (not tracked in Git).
- `requirements.txt`: Lists Python dependencies.
- `README.md`: Project documentation (this file).
- `asset/`: Directory for storing images and other assets (contains `demo.png`).

## Dependencies

Key dependencies listed in `requirements.txt`:
- `streamlit`: For the web interface
- `pandas`: For data manipulation
- `matplotlib`, `seaborn`, `plotly`: For visualizations
- `langchain`, `langchain-experimental`, `langchain-google-genai`: For LLM integration and CSV agent
- `python-dotenv`: For environment variable management

Install them using:
```bash
pip install streamlit pandas matplotlib seaborn plotly langchain langchain-experimental langchain-google-genai python-dotenv
```

## Troubleshooting

- **Google API Key Errors**:
  - Ensure your API key is valid and has access to the Gemini 1.5 Flash model.
  - Check that the `.env` file is in the project root and correctly formatted.
  - Verify your Google Cloud project has billing enabled.

- **CSV File Issues**:
  - Ensure the CSV is properly formatted with headers and no missing values in critical columns.
  - Check file encoding (UTF-8 is recommended).

- **Model Not Found**:
  - If you encounter a `404 models/gemini-1.5-flash` error, verify the model name and API version compatibility in `backend.py`.
  - Update the model name in `LLMAgent.initialize_llm` if needed (e.g., to `gemini-1.5-pro`).

- **Streamlit Errors**:
  - Clear the cache: `streamlit cache clear`.
  - Ensure all dependencies are installed and compatible with your Python version.

## Example Queries

- **Analysis**: "Calculate the correlation between sales and profit."
- **Visualization**: "Create a scatter plot of sales vs profit colored by region."
- **Summary**: "What are the top 5 categories by total sales?"

## Limitations

- Requires a stable internet connection for API calls.
- Limited to CSV files; other formats (e.g., Excel) are not supported.
- Visualization complexity depends on the LLM's code generation capabilities.
- Large datasets may slow down processing due to LLM query limits.

## Contributing

1. Fork the repository.
2. Create a feature branch: `git checkout -b feature/your-feature`.
3. Commit changes: `git commit -m "Add your feature"`.
4. Push to the branch: `git push origin feature/your-feature`.
5. Open a pull request.

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.

## Acknowledgments

- Built with [Streamlit](https://streamlit.io/) and [LangChain](https://www.langchain.com/).
- Powered by Google's [Gemini 1.5 Flash](https://cloud.google.com/ai/gemini) model.