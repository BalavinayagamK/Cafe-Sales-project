from flask import Flask, render_template, jsonify
from data_engine import CafeDataEngine
import json

app = Flask(__name__)
# Initialize the engine once
engine = CafeDataEngine()

@app.route('/')
def index():
    kpis = engine.get_kpis()
    charts_data = engine.get_sales_charts_data()
    return render_template('index.html', kpis=kpis, charts_data=json.dumps(charts_data))

@app.route('/sales')
def sales():
    kpis = engine.get_kpis()
    charts_data = engine.get_sales_charts_data()
    return render_template('sales.html', kpis=kpis, charts_data=json.dumps(charts_data))

@app.route('/products')
def products():
    kpis = engine.get_kpis()
    charts_data = engine.get_product_charts_data()
    return render_template('products.html', kpis=kpis, charts_data=json.dumps(charts_data))

@app.route('/insights')
def insights():
    kpis = engine.get_kpis()
    advanced = engine.get_advanced_insights()
    return render_template('insights.html', kpis=kpis, advanced=advanced)

# API endpoint for client-side data fetching (if needed)
@app.route('/api/data')
def get_data():
    kpis = engine.get_kpis()
    sales_data = engine.get_sales_charts_data()
    product_data = engine.get_product_charts_data()
    insights_data = engine.get_advanced_insights()
    return jsonify({
        'kpis': kpis,
        'sales_data': sales_data,
        'product_data': product_data,
        'insights': insights_data
    })

if __name__ == '__main__':
    # Using default port 5000, debug mode for development
    # In this environment, run with debug=False if it hangs
    app.run(debug=True, port=5000)
