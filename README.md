# 🤖 AI-Powered Code Reviewer and Quality Assistant

An intelligent system that automates code review, validates documentation, and generates high-quality docstrings using AI.  
This project improves code quality, consistency, and maintainability through analysis, validation, and visualization.

---

## 🚀 Features

- Parse Python code using AST  
- Extract and analyze docstrings  
- Calculate documentation coverage  
- Validate docstrings based on PEP-257  
- Generate docstrings using AI (Groq LLM)  
- Support multiple formats (Google, NumPy, reST)  
- Automatically apply generated docstrings  
- Perform testing using pytest  
- Interactive dashboard using Streamlit  

---

## 🏗️ System Workflow
User Input ↓ File Loading ↓ Parsing (AST) ↓ Docstring Extraction ↓ Coverage Calculation ↓ Validation (PEP-257) ↓ Complexity Analysis (Radon) ↓ Docstring Style Selection ↓ AI Docstring Generation ↓ Apply Changes ↓ Testing (pytest) ↓ Dashboard Visualization
---

## 🧩 Project Structure
AI Powered/ 
│ 
├── core/ 
│ ├── docstring_extractor.py 
│ ├── docstring_generator.py
│ ├── docstring_writer.py 
│ ├── validator.py
│ ├── complexity_analyzer.py 
│ ├── coverage_calculator.py
│
├── ui/
│ ├── dashboard_view.py
│ ├── doc_strings_view.py 
│ ├── validation_view.py
│
├── utils/
│ ├── file_loader.py
│ ├── theme_utils.py 
│ 
├── experiments/
│ ├── llm_backend.py
│
├── tests/
│
├── storage/
│ ├── pytest_results.json
│
├── part1_main_app.py 
├── requirements.txt
├── .env
└── README.md
---

## 🛠️ Tech Stack

### Programming Language
- Python  

### Core Technologies
- AST (Abstract Syntax Tree)  
- Radon (Cyclomatic Complexity)  

### AI & ML
- Groq LLM  
- LangChain  

### Frontend
- Streamlit  

### Testing
- pytest  

### Data Handling
- pandas  

### Tools
- Git  
- VS Code  
- dotenv  

---

## ⚙️ Installation & Setup

### 1. Clone Repository
git clone <your-repo-link>
cd AI Powered

### 2. Create Virtual Environment
python -m venv venv
venv\Scripts\activate

### 3. Install Dependencies
pip install -r requirements.txt

### 4. Setup Environment Variables
Create a .env file in the root folder:
GROQ_API_KEY=your_api_key_here

## ▶️ Run the Application
streamlit run part1_main_app.py

## 🧪 Run Tests
pytest tests

## 📊 Outputs
Docstring validation results
AI-generated docstrings
Complexity analysis
Coverage metrics
Test reports
Interactive dashboard visualization

## 🔐 Security
Uses dotenv to manage environment variables
API keys are securely stored outside source code

## 📌 Conclusion
This project automates code review and documentation using AI.
It improves code quality, ensures consistency, and reduces manual effort for developers.

## 🔮 Future Scope
Support for multiple programming languages
Integration with IDEs like VS Code
Real-time code assistance
Advanced bug detection and optimization
Cloud-based deployment

## 👩‍💻 Author
Pragathi Reddy Marepally



