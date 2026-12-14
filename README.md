
# 🌍 End-to-End Country Data Pipeline & Analytics System

## 📌 Project Overview

The **End-to-End Country Data Pipeline & Analytics System** is a Python-based data engineering project that collects country information through web scraping, stores it in an SQLite database, exposes the data through a REST API using FastAPI, and performs data analysis and visualization.

The project extracts the first 20 countries from [Scrape This Site](https://www.scrapethissite.com/pages/simple/).

### Data Fields
- Country Name
- Capital City
- Population
- Area (sq. km)

## 🎯 Project Objectives

- Scrape country information from a real-world website.
- Extract and clean structured country data.
- Store country records in an SQLite database.
- Implement CRUD operations using Object-Oriented Programming (OOP).
- Use Country Name as the natural primary key.
- Develop REST API endpoints using FastAPI.
- Retrieve API data using Python Requests.
- Convert JSON responses into a Pandas DataFrame.
- Export processed data into a CSV file.
- Generate a scatter plot comparing population and area.

## 🏗️ System Architecture

```text
       Source Website
      (Scrape This Site)
              |
              v
      Web Scraping Engine
        (scraper.py)
              |
              v
       Data Extraction
      (First 20 Countries)
              |
              v
       SQLite Database
        (countries.db)
              |
              v
        FastAPI Server
          (main.py)
              |
              v
        Python Client
         (client.py)
              |
              v
       Pandas DataFrame
              |
         +----+----+
         |         |
         v         v
      CSV Export  Visualization
         |         |
         v         v
 exported_       population_vs_
 countries.csv   area.png
```

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| BeautifulSoup4 | Web scraping |
| Requests | HTTP requests and API communication |
| SQLite | Database management |
| FastAPI | REST API development |
| Uvicorn | ASGI server |
| Pydantic | Data validation |
| Pandas | Data processing |
| Matplotlib | Data visualization |
| VS Code | Development environment |

## 📂 Project Structure

```text
Country_Data_Pipeline/
│
├── venv/
│
├── scraper.py
├── database.py
├── main.py
├── client.py
├── visualization.py
│
├── countries.db
├── exported_countries.csv
├── population_vs_area.png
│
├── requirements.txt
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
```

### 2. Navigate to Project Directory

```bash
cd Country_Data_Pipeline
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate Virtual Environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

## 🚀 Project Execution

Follow these steps in order to execute the complete pipeline.

### Step 1: Run the Web Scraper

```bash
python scraper.py
```

**Functionality:**
- Connects to the target website.
- Extracts the first 20 country records.
- Collects country name, capital, population, and area.
- Converts population into an integer and area into a float.
- Inserts the extracted records into SQLite.

### Step 2: Initialize SQLite Database

The database and table are automatically created through the `CountryDatabaseManager` class.

**Database:** `countries.db`

**Database Schema:**

| Column | Data Type | Constraint |
|---|---|---|
| country_name | TEXT | PRIMARY KEY |
| capital | TEXT | NOT NULL |
| population | INTEGER | NOT NULL |
| area | REAL | NOT NULL |

### Step 3: Start the FastAPI Server

```bash
uvicorn main:app --reload
```

API Base URL:

```text
http://127.0.0.1:8000
```

Interactive Swagger Documentation:

[http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

### Step 4: Run the Client Application

Open a new terminal while keeping the FastAPI server running.

```bash
python client.py
```

**Functionality:**
- Sends a GET request to FastAPI.
- Retrieves all country records.
- Converts the JSON response into a Pandas DataFrame.
- Prints the DataFrame.
- Exports data into `exported_countries.csv`.

### Step 5: Generate Data Visualization

```bash
python visualization.py
```

**Functionality:**
- Reads the exported CSV file.
- Generates a scatter plot.
- Saves the chart as `population_vs_area.png`.

## 🔗 REST API Endpoints

| HTTP Method | Endpoint | Description |
|---|---|---|
| GET | `/countries` | Retrieve all countries |
| GET | `/countries/{country_name}` | Retrieve a country by name |
| POST | `/countries` | Create a new country |
| PUT | `/countries/{country_name}` | Update an existing country |
| DELETE | `/countries/{country_name}` | Delete a country |

### Example API Request

**POST - Create a Country**

Endpoint:

```text
POST http://127.0.0.1:8000/countries
```

Request Body:

```json
{
  "country_name": "Testland",
  "capital": "Test City",
  "population": 1000000,
  "area": 50000.0
}
```

## 📊 Data Visualization

The project generates a scatter plot to analyze the relationship between country population and geographical area.

**Visualization Parameters:**

- X-axis: Population
- Y-axis: Area (sq. km)
- Chart Type: Scatter Plot
- Library: Matplotlib

**Output File:** `population_vs_area.png`

## 📁 Project Outputs

| File | Description |
|---|---|
| `countries.db` | SQLite database containing country records |
| `exported_countries.csv` | Exported country data |
| `population_vs_area.png` | Population versus area scatter plot |

### 📈 Visualization Preview

![Population vs Area](population_vs_area.png)

## 🧪 Testing and Validation

The following functionalities are tested through FastAPI Swagger UI:

1. Retrieve all country records.
2. Retrieve an individual country using its name.
3. Insert a new country record.
4. Update an existing country record.
5. Delete a country record.

The complete pipeline is validated using the SQLite database, exported CSV file, and generated scatter plot.

## 💡 Key Learning Outcomes

- Web scraping using BeautifulSoup.
- HTTP communication using Requests.
- Object-Oriented Programming in Python.
- SQLite database design and CRUD operations.
- Natural primary key implementation.
- RESTful API development using FastAPI.
- Data validation using Pydantic.
- Data processing using Pandas.
- CSV file generation.
- Data visualization using Matplotlib.
- End-to-end data pipeline integration.

## 🔮 Future Enhancements

- Expand scraping to include all available countries.
- Implement automated scheduled data collection.
- Add logging and exception handling.
- Introduce automated unit and integration testing.
- Add pagination, filtering, and sorting to API endpoints.
- Develop an interactive dashboard using Streamlit.
- Deploy the FastAPI application to a cloud platform.

## 👨‍💻 Project Information

**Project Title:** End-to-End Country Data Pipeline & Analytics System

**Project Type:** Capstone Project

**Programming Language:** Python

**Database:** SQLite

**API Framework:** FastAPI

**Development Environment:** Visual Studio Code

**Data Source:** [Scrape This Site](https://www.scrapethissite.com/pages/simple/)

