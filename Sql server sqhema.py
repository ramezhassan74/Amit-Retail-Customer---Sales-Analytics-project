import pyodbc
from tqdm import tqdm
import random
from datetime import datetime, timedelta
import time
import uuid

# ======================================
# Database Connection
# ======================================
def connect():
    return pyodbc.connect(
        'DRIVER={ODBC Driver 17 for SQL Server};'
        'SERVER=HP\\SQLEXPRESS;'      
        'DATABASE=RetailAnalytics;'     
        'Trusted_Connection=yes;'
        'TrustServerCertificate=yes;'
    )


# ========== CONFIG ==========
NUM_CUSTOMERS = 5000     
NUM_BRANCHES = 10          
NUM_PRODUCTS = 500       
NUM_SALES = 50000          
NUM_REVIEWS = 10000       

BATCH_SIZE_CUSTOMERS = 1000 
BATCH_SIZE_PRODUCTS = 500
BATCH_SIZE_SALES = 2000
BATCH_SIZE_REVIEWS = 1000
# ===========================

# ---------- Sample Data ----------
first_names = [
    "Ahmed","Mohamed","Mostafa","Omar","Youssef","Ali","Hassan","Karim","Amr","Tamer",
    "Mona","Sara","Nour","Amaal","Fatma","Dina","Heba","Rania","Salma","Noha"
]

last_names = [
    "Elsayed","Ibrahim","Hassan","Abdelrahman","Mahmoud","Farouk","Khaled","Saeed",
    "Hamed","Yahia","Fouad","Ramadan","Sultan","Samir","Nassef","Ezz","Galal","Morsi","Nabil","Yassin"
]

product_templates = [
    ("Milk 1L", "Dairy"), ("Yogurt 400g", "Dairy"), ("Cheese 200g", "Dairy"),
    ("White Bread", "Bakery"), ("Brown Bread", "Bakery"), ("Croissant", "Bakery"),
    ("Water 1.5L", "Drinks"), ("Orange Juice 1L", "Drinks"), ("Cola 330ml", "Drinks"),
    ("Chips 200g", "Snacks"), ("Biscuits 250g", "Snacks"), ("Chocolate Bar", "Snacks"),
    ("Rice 5kg", "Grocery"), ("Pasta 500g", "Grocery"), ("Sugar 1kg", "Grocery"),
    ("Tomato Paste 400g", "Canned"), ("Tuna 180g", "Canned"), ("Beans 400g", "Canned"),
    ("Frozen Peas 400g", "Frozen"), ("Frozen Chicken 1kg", "Frozen"),
    ("Apple 1kg", "Produce"), ("Banana 1kg", "Produce"), ("Potato 1kg", "Produce"),
    ("Detergent 2L", "Cleaning"), ("Dish Soap 500ml", "Cleaning"), ("Toilet Cleaner 1L", "Cleaning"),
    ("Toothpaste 100ml", "Personal Care"), ("Shampoo 400ml", "Personal Care"), ("Soap Bar", "Personal Care"),
    ("Eggs 12pcs", "Dairy"), ("Olive Oil 1L", "Grocery")
]

cities = ["Cairo","Alexandria","Giza","Tanta","Mansoura","Ismailia","Suez","Asyut","Hurghada","Luxor"]

brand_suffixes = ["Almasri", "Nile", "Sunny", "Fresh", "Royal", "Super", "Good", "Pure", "Golden"]

# ======================================
# Helper functions
# ======================================
def rand_phone():
    return f"010{random.randint(10000000,99999999)}"

def random_date_between(start_days_ago=365*5, end_days_ago=0):
    now = datetime.now()
    start = now - timedelta(days=start_days_ago)
    end = now - timedelta(days=end_days_ago)
    delta = end - start
    return start + timedelta(seconds=random.randint(0, int(delta.total_seconds())))

def gen_products(n):
    products = []
    pid = 1
    while len(products) < n:
        for name, cat in product_templates:
            brand = random.choice(brand_suffixes)
            item_name = f"{name} - {brand}"
            price = round(random.uniform(5, 400), 2)
            products.append((f"P{pid:06}", item_name, cat, brand, price))
            pid += 1
            if len(products) >= n:
                break
    return products

def gen_customers(n):
    customers = []
    for i in range(1, n+1):
        fname = random.choice(first_names)
        lname = random.choice(last_names)
        cid = f"C{i:06}"
        name_plain = f"{fname} {lname}"
        gender = "M" if fname not in ["Mona","Sara","Nour","Amaal","Fatma","Dina","Heba","Rania","Salma","Noha"] else "F"
        age = random.randint(18, 70)
        join_date = random_date_between(start_days_ago=365*5, end_days_ago=0)
        city = random.choice(cities)
        phone = rand_phone()
        email = f"{fname.lower()}.{lname.lower()}{i:04}@example.com"
        customers.append((cid, name_plain, gender, age, join_date, city, phone, email))
    return customers

def gen_branches(n):
    branches = []
    for i in range(1, n+1):
        bid = f"B{i:03}"
        city = random.choice(cities)
        name = f"{city} Branch {i:03}"
        manager = f"{random.choice(first_names)} {random.choice(last_names)}"
        branches.append((bid, name, city, manager))
    return branches

def gen_sale_datetime(years_back=2):
    return random_date_between(start_days_ago=365*years_back, end_days_ago=0)

def gen_reviews(customers_list, products_list, sales_ids, n_reviews):
    reviews = []
    for i in range(n_reviews):
        rid = str(uuid.uuid4())
        cust = random.choice(customers_list)[0]
        prod = random.choice(products_list)[0]
        sale_id = random.choice(sales_ids) if random.random() < 0.6 else None
        rating = random.randint(1,5)
        templates = [
            "Excellent product, very satisfied.",
            "Good quality, will buy again.",
            "Average, expected better packaging.",
            "Not satisfied, arrived damaged.",
            "Amazing! highly recommended.",
            "Pricey for the quality."
        ]
        text = random.choice(templates)
        review_date = gen_sale_datetime(2)
        reviews.append((rid, cust, prod, sale_id, rating, text, review_date))
    return reviews

def batch_insert(cursor, sql, rows, batch_size=1000, commit_each=True):
    batch = []
    total = 0
    for r in rows:
        batch.append(r)
        if len(batch) >= batch_size:
            cursor.executemany(sql, batch)
            if commit_each:
                cursor.connection.commit()
            total += len(batch)
            print(f"Inserted {total} rows...")
            batch = []
    if batch:
        cursor.executemany(sql, batch)
        if commit_each:
            cursor.connection.commit()
        total += len(batch)
        print(f"Inserted total {total} rows (final).")
    return total

# ---------- MAIN ----------
def main():
    start_time = time.time()
    conn = connect()
    cur = conn.cursor()

    try:
        # --------- Branches ----------
        print(f"\nGenerating {NUM_BRANCHES} branches...")
        branches = gen_branches(NUM_BRANCHES)
        branches_sql = "INSERT INTO Branches (BranchID, BranchName, City, Manager) VALUES (?, ?, ?, ?)"
        batch_insert(cur, branches_sql, branches, batch_size=NUM_BRANCHES, commit_each=True)

        # --------- Customers ----------
        print(f"\nGenerating {NUM_CUSTOMERS} customers...")
        customers = gen_customers(NUM_CUSTOMERS)
        customers_sql = """
        INSERT INTO Customers (CustomerID, Name, Gender, Age, JoinDate, City, Phone, Email)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """
        batch_insert(cur, customers_sql, customers, batch_size=BATCH_SIZE_CUSTOMERS, commit_each=True)

        # --------- Products ----------
        print(f"\nGenerating {NUM_PRODUCTS} products...")
        products = gen_products(NUM_PRODUCTS)
        products_sql = "INSERT INTO Products (ProductID, ProductName, Category, Brand, UnitPrice) VALUES (?, ?, ?, ?, ?)"
        batch_insert(cur, products_sql, products, batch_size=BATCH_SIZE_PRODUCTS, commit_each=True)

        price_map = {pid: price for (pid, _, _, _, price) in products}

        # --------- Sales & Details ----------
        print(f"\nGenerating {NUM_SALES} sales and sale details...")
        sales_sql = "INSERT INTO Sales (SaleID, CustomerID, BranchID, SaleDate, TotalAmount) VALUES (?, ?, ?, ?, ?)"
        details_sql = "INSERT INTO SaleDetails (SaleDetailID, SaleID, ProductID, Quantity, UnitPrice) VALUES (?, ?, ?, ?, ?)"

        sales_batch = []
        details_batch = []
        sales_ids = []

        for i in tqdm(range(1, NUM_SALES + 1), desc="Sales"):
            sale_id = f"S{i:08}"
            cust_idx = random.randint(1, NUM_CUSTOMERS)
            cust_id = f"C{cust_idx:06}"
            branch_id = f"B{random.randint(1, NUM_BRANCHES):03}"
            sdate = gen_sale_datetime(2)
            num_items = random.randint(1, 6)
            total_amount = 0
            chosen = set()

            for _ in range(num_items):
                pid_num = random.randint(1, NUM_PRODUCTS)
                pid = f"P{pid_num:06}"
                if pid in chosen:
                    continue
                chosen.add(pid)
                price = price_map.get(pid, 20)
                qty = random.randint(1, 5)
                total_amount += price * qty
                detail_id = str(uuid.uuid4())
                details_batch.append((detail_id, sale_id, pid, qty, price))

            sales_batch.append((sale_id, cust_id, branch_id, sdate, round(total_amount, 2)))
            sales_ids.append(sale_id)

            if i % BATCH_SIZE_SALES == 0:
                cur.executemany(sales_sql, sales_batch)
                cur.executemany(details_sql, details_batch)
                conn.commit()
                sales_batch = []
                details_batch = []

        if sales_batch:
            cur.executemany(sales_sql, sales_batch)
            cur.executemany(details_sql, details_batch)
            conn.commit()

        # --------- Reviews ----------
        print(f"\nGenerating {NUM_REVIEWS} reviews...")
        reviews = gen_reviews(customers, products, sales_ids, NUM_REVIEWS)
        reviews_sql = """
        INSERT INTO Reviews (ReviewID, CustomerID, ProductID, SaleID, Rating, ReviewText, ReviewDate)
        VALUES (?, ?, ?, ?, ?, ?, ?)
        """
        batch_insert(cur, reviews_sql, reviews, batch_size=BATCH_SIZE_REVIEWS, commit_each=True)

        print("\n✅ DONE SUCCESSFULLY!")

    except Exception as e:
        print("\n❌ ERROR:", str(e))
        conn.rollback()

    finally:
        cur.close()
        conn.close()

if __name__ == "__main__":
    main()
