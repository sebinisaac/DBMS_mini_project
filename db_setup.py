from config import get_db

def setup_database():
    db = get_db()
    cursor = db.cursor()

    # Create Database
    cursor.execute("CREATE DATABASE IF NOT EXISTS emall_db")
    cursor.execute("USE emall_db")

    # CATEGORY
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS shop_category(
        category_id INT AUTO_INCREMENT PRIMARY KEY,
        category_name VARCHAR(50)
    )
    """)

    # SHOP
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS shop(
        shop_id INT AUTO_INCREMENT PRIMARY KEY,
        shop_name VARCHAR(100),
        area_sqft INT,
        category_id INT
    )
    """)

    # ALLOCATION
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS allocation(
        allocation_id INT AUTO_INCREMENT PRIMARY KEY,
        shop_id INT,
        tenant_name VARCHAR(100),
        rent DECIMAL(10,2)
    )
    """)

    # REVENUE
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS revenue(
        revenue_id INT AUTO_INCREMENT PRIMARY KEY,
        allocation_id INT,
        amount DECIMAL(10,2),
        revenue_date DATE
    )
    """)

    db.commit()
    print("✅ Database Ready")

if __name__ == "__main__":
    setup_database()