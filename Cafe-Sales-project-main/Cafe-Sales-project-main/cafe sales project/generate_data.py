import csv
import random
import datetime
import os

def generate_data(file_path='cafe_sales_data.csv'):
    """Generates a realistic synthetic dataset using only native python."""
    num_rows = 1200
    
    # Date and Time
    start_date = datetime.date(2025, 1, 1)
    
    # Product Categories and Items
    catalog = {
        'Coffee': [('Espresso', 2.5), ('Latte', 4.0), ('Cappuccino', 3.5), ('Mocha', 4.5), ('Flat White', 3.8)],
        'Tea': [('Green Tea', 3.0), ('Chai Latte', 3.5), ('Black Tea', 2.5), ('Earl Grey', 3.0)],
        'Snacks': [('Croissant', 3.0), ('Muffin', 3.5), ('Sandwich', 6.0), ('Cookie', 2.0), ('Bagel', 4.0)],
        'Dessert': [('Cheesecake', 5.5), ('Brownie', 4.0), ('Apple Pie', 4.5), ('Chocolate Cake', 5.0)]
    }
    
    # Generate Rows
    data = []
    for i in range(num_rows):
        category = random.choice(list(catalog.keys()))
        item_name, price = random.choice(catalog[category])
        quantity = random.randint(1, 3)
        payment_method = random.choices(['Cash', 'UPI', 'Card'], weights=[0.2, 0.5, 0.3], k=1)[0]
        customer_type = random.choices(['New', 'Returning'], weights=[0.4, 0.6], k=1)[0]
        
        # Sort date random within 90 days
        date = start_date + datetime.timedelta(days=random.randint(0, 90))
        hour = random.randint(7, 21)
        minute = random.randint(0, 59)
        second = random.randint(0, 59)
        time_str = f"{hour:02d}:{minute:02d}:{second:02d}"
        
        data.append({
            'Date': date.strftime('%Y-%m-%d'),
            'Time': time_str,
            'Item Name': item_name,
            'Category': category,
            'Quantity': quantity,
            'Price': price,
            'Total Price': round(quantity * price, 2),
            'Payment Method': payment_method,
            'Customer Type': customer_type
        })
    
    # Sort data by Date and Time
    data.sort(key=lambda x: (x['Date'], x['Time']))
    
    keys = data[0].keys()
    with open(file_path, 'w', newline='') as f:
        dict_writer = csv.DictWriter(f, fieldnames=keys)
        dict_writer.writeheader()
        dict_writer.writerows(data)
    
    print(f"Generated {num_rows} rows of data at {file_path}")

if __name__ == "__main__":
    generate_data()
