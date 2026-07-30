# 📈 AI-Based Long-Term Investment Advisory System

![Python](https://img.shields.io/badge/Python-3.11%2B-blue?style=for-the-badge\&logo=python)
![FastAPI](https://img.shields.io/badge/FastAPI-0.100%2B-009688?style=for-the-badge\&logo=fastapi)
![JavaScript](https://img.shields.io/badge/JavaScript-ES6-F7DF1E?style=for-the-badge\&logo=javascript)
![HTML5/CSS3](https://img.shields.io/badge/HTML5%20%26%20CSS3-UI-E34F26?style=for-the-badge\&logo=html5)
![Machine Learning](https://img.shields.io/badge/AI-Optimization-FF6F00?style=for-the-badge)

An intelligent, data-driven **Decision Support System (DSS)** that generates personalized long-term investment portfolios. The system analyzes live market data, evaluates user-defined risk profiles, and applies **Simulated Annealing** and **Hill Climbing** optimization algorithms to recommend optimized capital allocation strategies.

---

## 📂 Repository

**GitHub Repository**

https://github.com/Abdul-Jabbar311/ai_investment_dss

---

## ✨ Core Features

* 📊 Live market data integration using **Yahoo Finance (yfinance)**.
* ⚡ Smart daily CSV caching to reduce API requests and improve performance.
* 🧠 Heuristic asset scoring based on:

  * CAGR
  * Volatility
  * Stability
  * Dividend Yield
  * Liquidity
* 📈 Portfolio optimization using **Simulated Annealing** and **Hill Climbing**.
* 🌐 Responsive web dashboard built with **HTML5, CSS3, and JavaScript**.
* ⚙️ RESTful API powered by **FastAPI**.
* 📉 Personalized portfolio recommendations based on user investment preferences.

---

## 🚀 Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Abdul-Jabbar311/ai_investment_dss.git
cd ai_investment_dss
```

---

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

### Windows

```bash
venv\Scripts\activate
```

### macOS / Linux

```bash
source venv/bin/activate
```

---

### 3. Install Required Packages

```bash
pip install -r requirements.txt
```

---

### 4. Start the FastAPI Backend

```bash
uvicorn api:app --reload
```

The backend will be available at:

* **Base URL:** http://127.0.0.1:8000
* **Swagger Documentation:** http://127.0.0.1:8000/docs

---

## 💻 Running the Frontend

1. Open the project in **Visual Studio Code**.
2. Install the **Live Server** extension.
3. Navigate to the `frontend` directory.
4. Open **index.html** using **Live Server**.

The application will launch at:

```text
http://127.0.0.1:5500
```

---

## 🛠 Tech Stack

### Backend

* Python
* FastAPI
* Uvicorn

### Data Processing

* Pandas
* NumPy
* yfinance

### Machine Learning & Optimization

* Scikit-learn
* Simulated Annealing
* Hill Climbing

### Frontend

* HTML5
* CSS3
* JavaScript (ES6)

---

## 🔒 API Endpoints

| Method |       Endpoint      | Description                                                                      |
| :----: | :-----------------: | -------------------------------------------------------------------------------- |
|   GET  |         `/`         | Health Check                                                                     |
|  POST  | `/api/run-pipeline` | Executes the investment pipeline and returns optimized portfolio recommendations |

### Request

The API accepts user investment constraints in JSON format.

### Response

The API returns:

* Approved investment matrix
* Recommended portfolio
* Capital allocation
* Portfolio weights
* Optimization results

---

## 📊 System Architecture & Data Flow

```mermaid
graph TD
    A([User Dashboard])
    B(FastAPI Backend)
    C{Smart Cache}
    D[(Local CSV Storage)]
    E((Yahoo Finance API))
    F[Feature Engineering]
    G[Heuristic Scoring]
    H[Portfolio Optimizer]
    I([Optimized Portfolio])

    A -->|Investment Details| B
    B --> C
    C -->|Cached Data| D
    C -->|Fetch Latest Data| E
    E --> D
    D --> F
    F --> G
    G --> H
    H --> B
    B -->|JSON Response| I
    I --> A

    classDef user fill:#2b3a42,stroke:#3f5765,color:#fff
    classDef api fill:#009688,stroke:#00796b,color:#fff
    classDef data fill:#2980b9,stroke:#2471a3,color:#fff
    classDef logic fill:#e67e22,stroke:#d35400,color:#fff
    classDef result fill:#8e44ad,stroke:#732d91,color:#fff

    class A user
    class B api
    class C,D,E data
    class F,G,H logic
    class I result
```

---

## 👨‍💻 Author

**Abdul Jabbar**

Computer Science Student | AI & Full-Stack Development Enthusiast

GitHub: https://github.com/Abdul-Jabbar311

---

## 📄 License

This project is intended for **educational and research purposes**.
