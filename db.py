import sqlite3

def get_connection():
    # এটি প্রজেক্ট ফোল্ডারে database.db নামে একটি ফাইল তৈরি করবে
    conn = sqlite3.connect('database.db')
    conn.row_factory = sqlite3.Row  # যাতে কলামের নাম দিয়ে ডাটা পড়া যায়
    return conn

def init_db():
    conn = get_connection()
    cursor = conn.cursor()
    # টেবিলগুলো তৈরি করার কমান্ড
    cursor.execute('''CREATE TABLE IF NOT EXISTS Victims (
        VictimID INTEGER PRIMARY KEY AUTOINCREMENT,
        Name TEXT, NID TEXT, District TEXT, 
        DisasterType TEXT, FamilyMembers INTEGER, DamageLevel TEXT)''')
    
    cursor.execute('''CREATE TABLE IF NOT EXISTS ReliefItems (
        ItemID INTEGER PRIMARY KEY AUTOINCREMENT,
        ItemName TEXT, QuantityAvailable INTEGER, ExpiryDate TEXT)''')
    
    cursor.execute('''CREATE TABLE IF NOT EXISTS Distribution (
        DistributionID INTEGER PRIMARY KEY AUTOINCREMENT,
        VictimID INTEGER, ItemID INTEGER, QuantityGiven INTEGER, 
        Date TIMESTAMP DEFAULT CURRENT_TIMESTAMP)''')
    conn.commit()
    conn.close()

# প্রথমবার রান করার সময় টেবিল তৈরি করবে
init_db()