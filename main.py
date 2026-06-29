from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import pandas as pd
from sqlalchemy import create_engine, URL
from fastapi import FastAPI
# 1. INITIALIZE FASTAPI
app = FastAPI()

# Enable CORS (Allows your future frontend to talk to this backend)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# 2. DATABASE CONFIGURATION
USER = "root"
PASSWORD = "sneha@10"  # Your password with @ is now safe!
HOST = "localhost"
PORT = "3306"
DB_NAME = "smart_city_db"

# Safely building the connection URL
connection_url = URL.create(
    drivername="mysql+pymysql",
    username=USER,
    password=PASSWORD,
    host=HOST,
    port=PORT,
    database=DB_NAME
)

# Create the engine
engine = create_engine(connection_url)

# 3. ENDPOINTS
@app.get("/")
def home():
    return {"message": "Smart City API is running! Go to /api/city/mumbai to see data."}

@app.get("/api/city/{city_name}")
def get_city_data(city_name: str):
    # Query logic
    query = f"SELECT * FROM city_analytics WHERE City = '{city_name.title()}';"
    
    # Fetch data using Pandas
    df = pd.read_sql(query, con=engine)
    
    # Convert to JSON format
    data_records = df.to_dict(orient="records")
    
    return {
        "requested_city": city_name,
        "total_records_found": len(data_records),
        "data": data_records
    }