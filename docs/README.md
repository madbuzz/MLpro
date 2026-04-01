# BMW Technical Assessment Action Plan

This repository contains solutions for the BMW technical assessment tasks. Below is the detailed action plan for each task.

## Task 1: Local LLM Chatbot
### Objectives:
- Develop a local LLM-powered chatbot
- Implement GPU acceleration (if available)
- Create user-friendly interface
- Set up local git repository

### Implementation Plan:
1. Set up development environment:
   - Initialize local git repository
   - Create Python virtual environment
   - Set up project structure

2. LLM Selection and Setup:
   - Research and select appropriate LLM (candidates: llama.cpp, GPT4All, or similar)
   - Implement model loading and inference
   - Add GPU acceleration support

3. Create Chat Interface:
   - Develop command-line or GUI interface
   - Implement chat history management
   - Add user input handling

4. Documentation:
   - Document model selection rationale
   - Include hardware specifications
   - Add setup instructions

## Task 2: Binary Classification
### Objectives:
- Perform binary classification on "Type" column
- Merge data from two tables using "ID" column

### Implementation Plan:
1. Data Processing:
   - Load and examine both CSV files
   - Merge tables using ID column
   - Perform data cleaning and preprocessing

2. Classification:
   - Analyze features and prepare data
   - Select and implement classification model
   - Evaluate model performance

## Task 3: Parts Similarity Analysis
### Objectives:
- Analyze parts descriptions
- Find 5 similar parts for each item
- Integrate solution with chatbot

### Implementation Plan:
1. Data Analysis:
   - Load and examine Parts.csv
   - Perform descriptive analysis
   - Document findings and challenges

2. Similarity Implementation:
   - Implement text preprocessing
   - Select and implement similarity algorithm
   - Find top 5 similar parts for each item

3. Chatbot Integration:
   - Design API for similarity queries
   - Integrate with Task 1 chatbot
   - Add documentation

## Task 4: Timestamp Difference
### Objectives:
- Calculate hour difference between timestamps
- Round to full hours

### Implementation Plan:
1. Implementation:
   - Create function for timestamp parsing
   - Calculate time difference
   - Implement rounding logic
   - Add test cases

## Task 5: Business Hours Difference
### Objectives:
- Extend Task 4 to consider business hours (09:00-17:00)
- Count only weekdays

### Implementation Plan:
1. Implementation:
   - Extend existing function
   - Add business hours logic
   - Add weekday filtering
   - Create test cases

## Current Progress
- ✅ Task 1: Chatbot - Complete
- 🔄 Task 2: Classification - In Progress
- 🔄 Task 3: Similarity Analysis - In Progress
- ✅ Task 4: Timestamp - Complete
- ✅ Task 5: Business Hours - Complete

## Next Steps
1. Complete binary classification implementation
2. Add visualization for classification results
3. Enhance similarity analysis
4. Add comprehensive testing
5. Improve error handling

## Notes
- Requires Python 3.10
- Ollama must be running
- GPU acceleration available through Ollama

## Project Structure 

## Tasks Implementation Status

### 1. Local LLM Chatbot ✅
- **Status**: Completed
- **Implementation**:
  - Uses Ollama with Mistral model
  - Console and Streamlit interfaces
  - Real-time chat with history
- **Files**:
  ```python
  # task1/chatbot.py
  class ChatBot:
      def __init__(self, model: str = "mistral") -> None:
          self.model = model
          self.base_url = "http://localhost:11434/api"
          self.history: list[Dict[str, str]] = []
  ```
- **Usage**:
  ```bash
  # Console interface
  python task1/chatbot.py
  
  # Web interface
  streamlit run app.py
  ```

### 2. Binary Classification 🔄
- **Status**: In Progress
- **Implementation**:
  - Data loading and merging
  - Table preprocessing
- **Features**:
  ```python
  def load_and_process_tables(file1, file2):
      df1 = pd.read_csv(file1)
      df2 = pd.read_csv(file2)
      return pd.merge(df1, df2, on='ID', how='inner')
  ```

### 3. Parts Similarity Analysis 🔄
- **Status**: Completed
- **Implementation**:
  - Using SentenceTransformer for embeddings
  - Cosine similarity calculation
  - Top-5 similar parts finder
- **Features**:
  ```python
  def find_similar_parts(df, description_col='DESCRIPTION', top_n=5):
      # Using Sentence Transformers
      model = SentenceTransformer('all-MiniLM-L6-v2')
      embeddings = model.encode(descriptions)
      similarity_matrix = cosine_similarity(embeddings)
  ```

### 4. Timestamp Difference ✅
- **Status**: Completed
- **Implementation**:
  - Hour difference calculation
  - Rounding to full hours
- **Features**:
  ```python
  def calculate_hours(ts1: str, ts2: str, business_hours: bool = False) -> float:
      dt1 = datetime.strptime(ts1, "%Y/%m/%d %H:%M")
      dt2 = datetime.strptime(ts2, "%Y/%m/%d %H:%M")
      diff = dt2 - dt1
      return round(diff.total_seconds() / 3600)
  ```

### 5. Business Hours Difference ✅
- **Status**: Completed
- **Implementation**:
  - Business hours (09:00-17:00)
  - Weekday-only calculation
- **Features**:
  ```python
  def calculate_hours(ts1: str, ts2: str, business_hours: bool = True):
      # Count only 09:00-17:00 on weekdays
      total_hours = 0
      current = dt1
      while current < dt2:
          if current.weekday() < 5 and 9 <= current.hour < 17:
              total_hours += 1
          current = current + pd.Timedelta(hours=1)
      return total_hours
  ```

## Dependencies
```text
altair==5.5.0
asttokens==3.0.0
attrs==25.1.0
blinker==1.9.0
cachetools==5.5.1
certifi==2025.1.31
charset-normalizer==3.4.1
click==8.1.8
colorama==0.4.6
comm==0.2.2
contourpy==1.3.1
cycler==0.12.1
debugpy==1.8.12
decorator==5.1.1
exceptiongroup==1.2.2
executing==2.2.0
filelock==3.17.0
fonttools==4.56.0
fsspec==2025.2.0
gitdb==4.0.12
GitPython==3.1.44
huggingface-hub==0.19.4
idna==3.10
ipykernel==6.29.5
ipython==8.32.0
jedi==0.19.2
Jinja2==3.1.5
joblib==1.4.2
jsonschema==4.23.0
jsonschema-specifications==2024.10.1
jupyter_client==8.6.3
jupyter_core==5.7.2
kiwisolver==1.4.8
markdown-it-py==3.0.0
MarkupSafe==3.0.2
matplotlib==3.10.0
matplotlib-inline==0.1.7
mdurl==0.1.2
mpmath==1.3.0
narwhals==1.27.1
nest-asyncio==1.6.0
networkx==3.4.2
nltk==3.9.1
numpy==1.24.3
packaging==23.2
pandas==2.1.4
parso==0.8.4
pillow==10.4.0
platformdirs==4.3.6
plotly==5.18.0
prompt_toolkit==3.0.50
protobuf==4.25.6
psutil==7.0.0
pure_eval==0.2.3
pyarrow==19.0.0
pydeck==0.9.1
Pygments==2.19.1
pyparsing==3.2.1
python-dateutil==2.9.0.post0
python-dotenv==1.0.0
pytz==2025.1
pywin32==308
PyYAML==6.0.2
pyzmq==26.2.1
referencing==0.36.2
regex==2024.11.6
requests==2.31.0
rich==13.7.0
rpds-py==0.22.3
safetensors==0.5.2
scikit-learn==1.3.2
scipy==1.15.2
seaborn==0.13.2
sentence-transformers==2.2.2
sentencepiece==0.2.0
six==1.17.0
smmap==5.0.2
stack-data==0.6.3
streamlit==1.32.0
sympy==1.13.3
tenacity==8.5.0
threadpoolctl==3.5.0
tokenizers==0.15.2
toml==0.10.2
torch==2.1.2
torchvision==0.16.2
tornado==6.4.2
tqdm==4.67.1
traitlets==5.14.3
transformers==4.36.2
typing_extensions==4.12.2
tzdata==2025.1
urllib3==2.3.0
watchdog==6.0.0
wcwidth==0.2.13

```

## Running the Application

1. **Start Ollama**:
```bash
ollama serve
```

2. **Run Streamlit App**:
```bash
streamlit run app.py
```

3. **Access the Interface**:
- Open browser at `http://localhost:8501`
- Navigate through tabs for different tasks
- Upload required files for analysis

## Testing
```bash
# Run chatbot tests
python task1/test_chat.py
```