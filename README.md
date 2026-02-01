# Agri-Llama

Presenting an innovative Question Answering (QA) system tailored exclusively for the agriculture industry. This cutting-edge solution is designed to assist farmers by efficiently addressing their queries and information needs.

# Agri-Llama

Presenting an innovative Question Answering (QA) system tailored exclusively for the agriculture industry. This cutting-edge solution is designed to assist farmers by efficiently addressing their queries and information needs.

## Setup

### 1. Create Virtual Environment
```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows (Command Prompt):
venv\Scripts\activate
# Windows (PowerShell):
venv\Scripts\Activate.ps1
# Linux/Mac:
source venv/bin/activate
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Configure Environment Variables
- Get a Hugging Face token from [Hugging Face](https://huggingface.co/settings/tokens)
- Set the token in `.env` file: `HF_TOKEN=your_token_here`
- Optional: For voice features, add OpenAI API key: `OPENAI_API_KEY=your_key_here`

### 4. Prepare the Vector Database
```bash
python ingest.py
```

### 5. Run the QA System
**Recommended way (auto-activates virtual environment):**
```bash
# Windows (double-click or run):
run_agri_llama.bat

# Or using PowerShell:
.\run_agri_llama.ps1
```

**Manual way (if you prefer to activate manually):**
```bash
# Activate environment first, then run:
python main.py
```

#### RAG Architecture:

Leveraging the **`Retrieval-Augmented Generation (RAG)`** architecture, the system seamlessly combines retriever and generator models. This dual-stage process enhances the system's ability to understand and provide contextually relevant answers to a wide range of queries relevant to farming practices.

#### Llama-3 8B chat LLM and  FAISS (In Memory Vector Store):

To optimize information retrieval, the system employs **`Meta-Llama-3-8B-Instruct`** and **`FAISS`** as an **`In-Memory Vector Store`**. This technology ensures **fast and accurate similarity searches**, allowing the retriever to extract pertinent information from the extensive agricultural dataset quickly.

#### Hugging Face Dataset:

The QA system is trained and validated using a carefully curated dataset from **Hugging Face**, specifically tailored to the nuances and complexities of agricultural terminology and context. We have used **`Tasfiul/Agricultural-dataset`** from Huggingface `datasets` library, consisting of **`175k rows of Question-Answer Pairs`** related to the agriculture domain.

#### Key Features:

**Farmers' Assistance:** The system is specifically crafted to excel in the agricultural domain, ensuring **accurate and contextually relevant responses** to queries related to farming techniques, crop management, pest control, and more.

**Real-time Responsiveness:** Leveraging the efficiency of **`Meta-Llama-3`, `FAISS`**, the system provides **quick and precise answers**, making it a valuable tool for farmers requiring rapid information retrieval.

**Scalability:** The architecture allows for easy scalability, enabling the addition of more data and features to enhance the system's performance over time.

#### Applications:

The RAG-based QA system, with its emphasis on assisting farmers, is a valuable tool for those in the agriculture industry, providing reliable and timely insights to enhance decision-making and farming practices.

In summary, this state-of-the-art QA system, empowered by **`RAG` architecture, `Meta-Llama-3` `FAISS`, and the Hugging Face `datasets`**, is specifically designed to support and assist farmers in addressing their queries within agriculture's dynamic and complex landscape.
