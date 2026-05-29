# Automated ETL Pipeline — Stack Overflow Developer Survey 2025

End-to-end ETL pipeline that extracts, transforms, and loads 
Stack Overflow Developer Survey data into PostgreSQL.

## Tech Stack
- Python + Pandas
- PostgreSQL + SQLAlchemy
- Logging module

## Pipeline Flow
Extract (CSV) → Transform (clean, normalize, explode) → Load (PostgreSQL)

## Tables Created
- respondents — 49,191 rows
- salaries — 23,934 rows  
- technologies — 194,584 rows (exploded from semicolon-separated)

## How to Run
1. Install: `pip install -r requirements.txt`
2. Create `.env` with DB credentials
3. Run: `python src/pipeline.py`
4. Check logs/ for run details