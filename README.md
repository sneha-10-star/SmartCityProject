# 🏙️ Smart City Executive Intelligence Dashboard

An interactive, full-stack data analytics dashboard designed to visualize urban infrastructure metrics, environmental distributions, and traffic KPIs. This project securely connects a local relational database to a clean, modern web interface via a high-performance REST API.

---

## 🚀 Key Features

* **Real-time Data Fetching:** Dynamic dropdown routing that retrieves specific city profiles instantly from a MySQL database.
* **Automated Data Storytelling:** An analytical engine that automatically generates a written narrative summarizing the city's health based on green cover and pollution metrics.
* **Interactive Visualization:** Clean data representation utilizing Chart.js for Infrastructure Balance (Bar Chart) and Environmental Distribution (Doughnut Chart).
* **Robust Backend Integration:** Secure database connectivity mapping through SQLAlchemy and high-performance routing managed by FastAPI.

---

## 🛠️ Tech Stack

* **Frontend:** HTML5, CSS3 (Modern variables & Flexbox/Grid layouts), JavaScript (ES6, Fetch API), Chart.js
* **Backend:** Python, FastAPI, Uvicorn (ASGI Server), Pandas, SQLAlchemy, PyMySQL
* **Database:** MySQL

---

## 📂 Project Structure

```text
├── main.py          # FastAPI application & database connection logic
└── index.html       # Dashboard user interface & visualization scripts
