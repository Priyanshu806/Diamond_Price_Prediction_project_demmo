# 💎 Diamond Price Prediction with Agentic AI

An intelligent, AI-powered web application that predicts diamond prices using Machine Learning and provides conversational assistance and budget-based diamond recommendations using Agentic AI.

## 🚀 Project Overview

The Diamond Price Prediction system helps users estimate diamond prices based on their characteristics, such as carat, cut, color, clarity, depth, table, and dimensions.

The application combines a Machine Learning prediction pipeline with an Agentic AI assistant to provide intelligent diamond-related insights and recommendations.

### ✨ Key Features

- **Diamond Price Prediction:** Predict diamond prices using a trained Machine Learning regression model.
- **Data Preprocessing:** Automated handling of categorical and numerical features.
- **Exploratory Data Analysis:** Analyze gemstone datasets to identify patterns and relationships.
- **AI Chatbot:** Interact with an AI assistant using natural language.
- **Agentic AI Integration:** Uses an LLM, memory, and tools to understand user queries and perform relevant actions.
- **Budget-Based Recommendations:** Help users identify diamonds within their specified budget.
- **Web Interface:** User-friendly interface built with Flask, HTML, and CSS.

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Machine Learning | Scikit-learn |
| Data Processing | Pandas, NumPy |
| Data Visualization | Matplotlib, Seaborn |
| Backend | Flask |
| Frontend | HTML, CSS, JavaScript |
| Generative AI | OpenAI API |
| Agentic AI | LangChain / Agent tools |
| Model Serialization | Pickle |
| Version Control | Git, GitHub |
| Deployment | Render |

## 🧠 Machine Learning Workflow

The project follows a structured Machine Learning pipeline:

1. **Data Collection:** Load the gemstone dataset.
2. **Exploratory Data Analysis:** Understand data distributions, correlations, and patterns.
3. **Data Ingestion:** Split the dataset into training and testing datasets.
4. **Data Transformation:** Apply feature encoding and scaling.
5. **Model Training:** Train and evaluate regression models.
6. **Model Serialization:** Save the trained model and preprocessing pipeline using Pickle.
7. **Prediction Pipeline:** Load the saved artifacts and predict diamond prices for new inputs.

## 🤖 Agentic AI Architecture

The project integrates Agentic AI to provide intelligent assistance.

### Main Components

- **LLM (OpenAI API):** Understands natural language queries and generates responses.
- **Memory:** Maintains relevant conversational context.
- **Tools:** Executes specific operations such as price prediction and diamond recommendations.
- **Agent:** Determines which tool or action is appropriate for the user's request.

### Workflow

User Query → LLM → Agent → Memory / Tool Selection → Tool Execution → LLM Response → User

Example queries:

- What is the estimated price of a 1-carat diamond?
- Recommend a diamond within ₹50,000.
- Explain the impact of diamond clarity on price.
- Compare different diamond characteristics.

## 📁 Project Structure

```text
DiamondPricePrediction2/
│
├── artifacts/
│   ├── model.pkl
│   ├── model_backup.pkl
│   ├── preprocessor.pkl
│   ├── preprocessor_backup.pkl
│   ├── raw.csv
│   ├── train.csv
│   └── test.csv
│
├── notebooks/
│   ├── EDA.ipynb
│   └── Model Training.ipynb
│
├── src/
│   ├── agents/
│   │   ├── __init__.py
│   │   ├── diamond_agent.py
│   │   ├── prompts.py
│   │   └── tools.py
│   │
│   ├── components/
│   │   ├── __init__.py
│   │   ├── data_ingestion.py
│   │   ├── data_transformation.py
│   │   └── model_trainer.py
│   │
│   ├── pipelines/
│   │   ├── __init__.py
│   │   ├── prediction_pipeline.py
│   │   └── training_pipeline.py
│   │
│   ├── exception.py
│   ├── logger.py
│   └── utils.py
│
├── static/
│   └── css/
│       └── style.css
│
├── templates/
│   ├── index.html
│   └── form.html
│
├── app.py
├── application.py
├── requirements.txt
├── test_agent.py
└── test_prediction.py
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Priyanshu806/Diamond_Price_Prediction_project_demmo.git
```

### 2. Navigate to the Project Directory

```bash
cd Diamond_Price_Prediction_project_demmo
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create a `.env` file locally:

```env
OPENAI_API_KEY=your_openai_api_key
```

Never commit your `.env` file or expose your API key publicly.

### 6. Run the Application

If `application.py` contains the Flask instance named `app`:

```bash
python application.py
```

Alternatively, if `app.py` is your Flask entry point:

```bash
python app.py
```

Open your browser:

```text
http://127.0.0.1:5000/
```

## 🌐 Deployment

The application can be deployed using Render.

**Deployment configuration:**

- Runtime: Python 3
- Branch: main
- Build Command:

```bash
pip install -r requirements.txt
```

- Start Command (if the Flask instance is in application.py):

```bash
gunicorn application:app
```

Configure the `OPENAI_API_KEY` environment variable in the Render dashboard.

## 🔐 Security

- Store API keys using environment variables.
- Never commit credentials or secret configuration files.
- Keep dependencies updated.
- Validate user inputs before processing predictions.

## 🔮 Future Enhancements

- Advanced diamond recommendation system.
- Improved conversational memory.
- Enhanced AI-powered diamond comparisons.
- Model performance monitoring.
- Interactive analytics dashboard.
- Production deployment and scalability improvements.

## 👨‍💻 Author

**Priyanshu Kumar**

B.Tech – Computer Science and Engineering

**GitHub:** [Priyanshu806](https://github.com/Priyanshu806)

**Project Repository:** [Diamond Price Prediction with Agentic AI](https://github.com/Priyanshu806/Diamond_Price_Prediction_project_demmo)

---

⭐ If you find this project interesting, consider giving the repository a star!
