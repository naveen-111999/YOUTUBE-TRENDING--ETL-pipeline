# YouTube Trending ETL Pipeline

🚀End-to-End Data Engineering Project using YouTube API, Apache Airflow, and PostgreSQL.

##  Project Overview
This project builds an automated ETL pipeline to extract trending video data from the YouTube Data API, transform the JSON response into structured format using Python, and load the processed data into a PostgreSQL database. The workflow is scheduled and managed using Apache Airflow.

---

##  Tech Stack
- Python
- YouTube Data API
- Pandas
- PostgreSQL
- Apache Airflow
- SQL

---

## ETL Workflow

1. **Extract**  
   Fetch trending video data from YouTube API.

2. **Transform**  
   Convert JSON response into structured tabular format using Pandas.

3. **Load**  
   Store processed data into PostgreSQL database.

4. **Orchestration**  
   Automate and schedule the workflow using Apache Airflow DAG.

---

##  Project Structure

- `dags/` – Airflow DAG file  
- `scripts/` – Python ETL scripts  
- `requirements.txt` – Required dependencies  
- `README.md` – Project documentation  

---

##  How to Run

1. Install required libraries:
2. Configure your YouTube API key inside the script.
3. Start Airflow:


4. Trigger the DAG from Airflow UI.

---

##  Output
Structured YouTube trending video data stored in PostgreSQL for analysis and dashboard visualization.

---

## Author
Naveen Kumar  
Aspiring Data Engineer
