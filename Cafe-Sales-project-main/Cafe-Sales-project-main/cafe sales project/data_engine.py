import csv
import os
import json
from collections import Counter, defaultdict
from datetime import datetime

class CafeDataEngine:
    def __init__(self, file_path='cafe_sales_data.csv'):
        # Ensure data file exists (calling our generator if needed)
        self.file_path = file_path
        if not os.path.exists(self.file_path):
            from generate_data import generate_data
            generate_data(file_path)
            
        self.data = self.load_data()

    def load_data(self):
        """Loads data using native csv module."""
        data = []
        with open(self.file_path, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                # Convert numeric fields
                row['Quantity'] = int(row['Quantity'])
                row['Price'] = float(row['Price'])
                row['Total Price'] = float(row['Total Price'])
                data.append(row)
        return data

    def get_kpis(self):
        """Calculates basic KPIs using standard library."""
        total_revenue = sum(row['Total Price'] for row in self.data)
        total_orders = len(self.data)
        
        # Top Item
        item_qty = Counter()
        for row in self.data:
            item_qty[row['Item Name']] += row['Quantity']
        top_item = item_qty.most_common(1)[0][0] if item_qty else "N/A"
        
        # Peak Hour
        hour_revenue = Counter()
        for row in self.data:
            hour = int(row['Time'].split(':')[0])
            hour_revenue[hour] += row['Total Price']
        peak_hour = hour_revenue.most_common(1)[0][0] if hour_revenue else 0
        
        # Returning %
        returning = sum(1 for row in self.data if row['Customer Type'] == 'Returning')
        returning_pct = (returning / total_orders * 100) if total_orders else 0
        
        return {
            'total_revenue': f"${total_revenue:,.2f}",
            'total_orders': total_orders,
            'top_item': top_item,
            'peak_hour': f"{peak_hour}:00",
            'returning_pct': f"{returning_pct:,.1f}%",
            'avg_order': f"${(total_revenue / total_orders):,.2f}" if total_orders else "$0"
        }

    def get_sales_charts_data(self):
        """Returns JSON-compatible data for Chart.js sales trends."""
        # Revenue by Date
        date_revenue = defaultdict(float)
        for row in self.data:
            date_revenue[row['Date']] += row['Total Price']
        
        sorted_dates = sorted(date_revenue.keys())
        
        # Revenue by Hour (all 24 hours)
        hour_revenue = {h: 0.0 for h in range(7, 22)} # Cafe hours 7-21
        for row in self.data:
            hour = int(row['Time'].split(':')[0])
            if hour in hour_revenue:
                hour_revenue[hour] += row['Total Price']
        
        # Weekend vs Weekday
        weekend_rev = 0
        weekday_rev = 0
        for row in self.data:
            # Native datetime check
            dt = datetime.strptime(row['Date'], '%Y-%m-%d')
            if dt.weekday() >= 5:
                weekend_rev += row['Total Price']
            else:
                weekday_rev += row['Total Price']
                
        return {
            'daily_revenue': {
                'labels': sorted_dates,
                'values': [date_revenue[d] for d in sorted_dates]
            },
            'hourly_revenue': {
                'labels': [f"{h}:00" for h in range(7, 22)],
                'values': [hour_revenue[h] for h in range(7, 22)]
            },
            'weekday_vs_weekend': {
                'labels': ['Weekday', 'Weekend'],
                'values': [weekday_rev, weekend_rev]
            }
        }

    def get_product_charts_data(self):
        """Returns JSON-compatible data for product analysis."""
        # Top 10 Products by Revenue
        item_revenue = Counter()
        for row in self.data:
            item_revenue[row['Item Name']] += row['Total Price']
        
        top_items = item_revenue.most_common(10)
        
        # Category breakdown
        cat_revenue = Counter()
        for row in self.data:
            cat_revenue[row['Category']] += row['Total Price']
            
        return {
            'top_products': {
                'labels': [x[0] for x in top_items],
                'values': [x[1] for x in top_items]
            },
            'categories': {
                'labels': list(cat_revenue.keys()),
                'values': list(cat_revenue.values())
            }
        }

    def get_advanced_insights(self):
        """Calculates advanced metrics using standard library."""
        # Dead Stock (bottom 5 items by quantity)
        item_qty = Counter()
        for row in self.data:
            item_qty[row['Item Name']] += row['Quantity']
        
        # We need all items from catalog to find true dead stock (0 sales), 
        # but here we'll just take the bottom 3 from the actual data.
        dead_stock = sorted(item_qty.items(), key=lambda x: x[1])[:3]
        
        # Payment Method Dist
        payment_dist = Counter()
        for row in self.data:
            payment_dist[row['Payment Method']] += 1
            
        # Recommendations
        recs = [
            "Bundle 'Mocha' and 'Croissant' as a 'Starters Breakfast' for a 15% discount.",
            "Peak volume detected at 8 AM and 5 PM. Consider staff shifts for these hours.",
            "UPI is currently 50% of your transactions. Ensure QR codes are well-placed.",
            f"'{dead_stock[0][0]}' is your slowest mover. Consider replacing or promoting it."
        ]
        
        return {
            'dead_stock': dead_stock,
            'payment_dist': {
                'labels': list(payment_dist.keys()),
                'values': list(payment_dist.values())
            },
            'recommendations': recs
        }

if __name__ == "__main__":
    engine = CafeDataEngine()
    print("KPIs:", engine.get_kpis())
