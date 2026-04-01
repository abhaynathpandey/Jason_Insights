# import json
# import sqlite3
# import csv
# import urllib.request

# # ---- STEP 1: LOAD JSON ----
# url = "https://jsonplaceholder.typicode.com/users"
# response = urllib.request.urlopen(url)
# data = json.loads(response.read().decode('utf-8'))

# # ---- STEP 2: CONNECT TO SQLITE ----
# conn = sqlite3.connect("users.db")
# cursor = conn.cursor()

# cursor.execute("PRAGMA foreign_keys = ON")

# # ---- STEP 3: CREATE TABLES ----
# cursor.execute("""
# CREATE TABLE IF NOT EXISTS users (
#     id INTEGER PRIMARY KEY,
#     name TEXT,
#     username TEXT,
#     email TEXT,
#     phone TEXT,
#     website TEXT
# )
# """)

# cursor.execute("""
# CREATE TABLE IF NOT EXISTS addresses (
#     id INTEGER PRIMARY KEY AUTOINCREMENT,
#     user_id INTEGER,
#     street TEXT,
#     suite TEXT,
#     city TEXT,
#     zipcode TEXT,
#     lat REAL,
#     lng REAL,
#     FOREIGN KEY(user_id) REFERENCES users(id)
# )
# """)

# cursor.execute("""
# CREATE TABLE IF NOT EXISTS companies (
#     id INTEGER PRIMARY KEY AUTOINCREMENT,
#     user_id INTEGER,
#     name TEXT,
#     catchPhrase TEXT,
#     bs TEXT,
#     FOREIGN KEY(user_id) REFERENCES users(id)
# )
# """)

# # ---- STEP 4: PREPARE CSV FILES ----
# users_file = open("users.csv", "w", newline='', encoding="utf-8")
# addresses_file = open("addresses.csv", "w", newline='', encoding="utf-8")
# companies_file = open("companies.csv", "w", newline='', encoding="utf-8")

# users_writer = csv.writer(users_file)
# addresses_writer = csv.writer(addresses_file)
# companies_writer = csv.writer(companies_file)

# # Write headers
# users_writer.writerow(["id", "name", "username", "email", "phone", "website"])
# addresses_writer.writerow(["user_id", "street", "suite", "city", "zipcode", "lat", "lng"])
# companies_writer.writerow(["user_id", "name", "catchPhrase", "bs"])

# # ---- VALIDATION HELPERS ----
# seen_user_ids = set()

# def is_valid_user(user):
#     # 1. Duplicate ID check
#     if user["id"] in seen_user_ids:
#         print(f"❌ Duplicate user id: {user['id']}")
#         return False
#     seen_user_ids.add(user["id"])

#     # 2. Email validation
#     if "@" not in user.get("email", ""):
#         print(f"❌ Invalid email for user id {user['id']}")
#         return False

#     # Address checks
#     address = user.get("address", {})
    
#     # 3. City null check
#     if not address.get("city"):
#         print(f"❌ Missing city for user id {user['id']}")
#         return False

#     # 4. Zipcode length check
#     zipcode = address.get("zipcode", "")
#     digits_only = ''.join(filter(str.isdigit, zipcode))
#     if len(digits_only) < 5:
#         print(f"❌ Invalid zipcode for user id {user['id']}")
#         return False

#     return True

# # ---- STEP 5: INSERT DATA + WRITE CSV ----
# for user in data:

#     if not is_valid_user(user):
#         continue  # Skip invalid records

#     # USERS
#     user_row = (
#         user["id"],
#         user["name"],
#         user["username"],
#         user["email"],
#         user["phone"],
#         user["website"]
#     )

#     cursor.execute("""
#     INSERT INTO users (id, name, username, email, phone, website)
#     VALUES (?, ?, ?, ?, ?, ?)
#     """, user_row)

#     users_writer.writerow(user_row)

#     # ADDRESSES
#     address = user["address"]
#     geo = address["geo"]

#     address_row = (
#         user["id"],
#         address["street"],
#         address["suite"],
#         address["city"],
#         address["zipcode"],
#         float(geo["lat"]),
#         float(geo["lng"])
#     )

#     cursor.execute("""
#     INSERT INTO addresses (user_id, street, suite, city, zipcode, lat, lng)
#     VALUES (?, ?, ?, ?, ?, ?, ?)
#     """, address_row)

#     addresses_writer.writerow(address_row)

#     # COMPANIES
#     company = user["company"]

#     company_row = (
#         user["id"],
#         company["name"],
#         company["catchPhrase"],
#         company["bs"]
#     )

#     cursor.execute("""
#     INSERT INTO companies (user_id, name, catchPhrase, bs)
#     VALUES (?, ?, ?, ?)
#     """, company_row)

#     companies_writer.writerow(company_row)

# # ---- STEP 6: CLEANUP ----
# conn.commit()
# conn.close()

# users_file.close()
# addresses_file.close()
# companies_file.close()

# print("✅ Valid data saved to SQLite AND CSV files!")

import json
import sqlite3
import csv
import urllib.request

URL = "https://jsonplaceholder.typicode.com/users"


# ---- FETCH DATA ----
def fetch_users():
    with urllib.request.urlopen(URL) as response:
        return json.loads(response.read().decode("utf-8"))


# ---- VALIDATION ----
def validate_user(user, seen_ids):
    uid = user.get("id")

    # Duplicate check
    if uid in seen_ids:
        print(f"❌ Duplicate user id: {uid}")
        return False
    seen_ids.add(uid)

    # Email check
    if "@" not in user.get("email", ""):
        print(f"❌ Invalid email for user id {uid}")
        return False

    address = user.get("address", {})

    # City check
    if not address.get("city"):
        print(f"❌ Missing city for user id {uid}")
        return False

    # Zipcode check
    zipcode = address.get("zipcode", "")
    digits = "".join(filter(str.isdigit, zipcode))
    if len(digits) < 5:
        print(f"❌ Invalid zipcode for user id {uid}")
        return False

    return True


# ---- DATABASE SETUP ----
def setup_database(conn):
    cursor = conn.cursor()
    cursor.execute("PRAGMA foreign_keys = ON")

    cursor.executescript("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY,
        name TEXT,
        username TEXT,
        email TEXT,
        phone TEXT,
        website TEXT
    );

    CREATE TABLE IF NOT EXISTS addresses (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        street TEXT,
        suite TEXT,
        city TEXT,
        zipcode TEXT,
        lat REAL,
        lng REAL,
        FOREIGN KEY(user_id) REFERENCES users(id)
    );

    CREATE TABLE IF NOT EXISTS companies (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        name TEXT,
        catchPhrase TEXT,
        bs TEXT,
        FOREIGN KEY(user_id) REFERENCES users(id)
    );
    """)
    return cursor


# ---- PROCESS DATA ----
def process_data(data, cursor, writers):
    seen_ids = set()

    users_writer, addr_writer, comp_writer = writers

    for user in data:
        if not validate_user(user, seen_ids):
            continue

        uid = user["id"]

        # USERS
        user_row = (
            uid,
            user["name"],
            user["username"],
            user["email"],
            user["phone"],
            user["website"]
        )
        cursor.execute(
            "INSERT INTO users VALUES (?, ?, ?, ?, ?, ?)", user_row
        )
        users_writer.writerow(user_row)

        # ADDRESS
        addr = user["address"]
        geo = addr["geo"]

        addr_row = (
            uid,
            addr["street"],
            addr["suite"],
            addr["city"],
            addr["zipcode"],
            float(geo["lat"]),
            float(geo["lng"])
        )
        cursor.execute("""
            INSERT INTO addresses 
            (user_id, street, suite, city, zipcode, lat, lng)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, addr_row)
        addr_writer.writerow(addr_row)

        # COMPANY
        comp = user["company"]
        comp_row = (
            uid,
            comp["name"],
            comp["catchPhrase"],
            comp["bs"]
        )
        cursor.execute("""
            INSERT INTO companies (user_id, name, catchPhrase, bs)
            VALUES (?, ?, ?, ?)
        """, comp_row)
        comp_writer.writerow(comp_row)


# ---- MAIN EXECUTION ----
def main():
    data = fetch_users()

    with sqlite3.connect("users.db") as conn, \
         open("users.csv", "w", newline='', encoding="utf-8") as uf, \
         open("addresses.csv", "w", newline='', encoding="utf-8") as af, \
         open("companies.csv", "w", newline='', encoding="utf-8") as cf:

        cursor = setup_database(conn)

        users_writer = csv.writer(uf)
        addr_writer = csv.writer(af)
        comp_writer = csv.writer(cf)

        # Headers
        users_writer.writerow(["id", "name", "username", "email", "phone", "website"])
        addr_writer.writerow(["user_id", "street", "suite", "city", "zipcode", "lat", "lng"])
        comp_writer.writerow(["user_id", "name", "catchPhrase", "bs"])

        process_data(data, cursor, (users_writer, addr_writer, comp_writer))

        conn.commit()

    print("✅ Valid data saved to SQLite AND CSV files!")


if __name__ == "__main__":
    main()