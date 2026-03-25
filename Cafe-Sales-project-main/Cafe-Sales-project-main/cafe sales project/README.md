# Café Sales Intelligence System

A premium, web-based Exploratory Data Analysis (EDA) dashboard for café owners.

## 🚀 Features
- **Real-time KPI Tracking**: Total Revenue, Top Item, Peak Hour, and Customer Retention.
- **Sales Trends**: Daily and hourly revenue analysis with a custom-built 1,200+ row dataset.
- **Product Performance**: Breakdown by category and identification of top-selling items.
- **Strategic Insights**: 
    - **Dead Stock Detection**: Identifies low-selling items to optimize inventory.
    - **Payment Analytics**: Visualization of cash vs card vs UPI transactions.
    - **Actionable Recommendations**: Automated business tips for revenue growth.

## 🛠️ Tech Stack
- **Backend**: Python (Flask)
- **Data Logic**: Native Python (optimised for compatibility)
- **Frontend**: HTML5, Modern CSS (Glassmorphism), JavaScript (Chart.js)
- **Icons & Fonts**: Font Awesome, Google Inter

## 📦 Project Structure
- `app.py`: The core web server.
- `data_engine.py`: Handle data loading, KPI processing, and trend analysis.
- `generate_data.py`: Creates the synthetic dataset (1,200+ rows).
- `templates/`: HTML views for the dashboard.
- `static/`: CSS and Client-side JS.

## 🏃 How to Run
1. Install requirements: `pip install flask`
2. Run the application: `python app.py`
3. Open in your browser: `http://127.0.0.1:5000`
