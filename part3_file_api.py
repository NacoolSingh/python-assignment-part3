# Part A - Write to file

with open("python_notes.txt", "w", encoding="utf-8") as file:
    file.write("Topic 1: Variables store data. Python is dynamically typed.\n")
    file.write("Topic 2: Lists are ordered and mutable.\n")
    file.write("Topic 3: Dictionaries store key-value pairs.\n")
    file.write("Topic 4: Loops automate repetitive tasks.\n")
    file.write("Topic 5: Exception handling prevents crashes.\n")

print("File written successfully.")

# Append 2 more lines

with open("python_notes.txt", "a", encoding="utf-8") as file:
    file.write("Topic 6: Functions help reuse code.\n")
    file.write("Topic 7: APIs allow communication between systems.\n")

print("Lines appended.")

# Part B - Read file

with open("python_notes.txt", "r", encoding="utf-8") as file:
    lines = file.readlines()

# Print numbered lines
print("\n--- File Content ---")
for i, line in enumerate(lines, start=1):
    print(f"{i}. {line.strip()}")

# Count total lines
print("\nTotal lines:", len(lines))

# Search keyword
keyword = input("\nEnter keyword to search: ").lower()

found = False
for line in lines:
    if keyword in line.lower():
        print(line.strip())
        found = True

if not found:
    print("No matching lines found.")

import requests

print("\n--- Fetching Products ---")

url = "https://dummyjson.com/products?limit=20"
response = requests.get(url)

data = response.json()
products = data["products"]

print("ID | Title | Category | Price | Rating")
print("----------------------------------------")

for p in products:
    print(f"{p['id']} | {p['title']} | {p['category']} | ${p['price']} | {p['rating']}")

print("\n--- Filtered (rating > 4.5) & Sorted ---")

filtered = []

for p in products:
    if p["rating"] > 4.5:
        filtered.append(p)

# sort by price (descending)
filtered.sort(key=lambda x: x["price"], reverse=True)

for p in filtered:
    print(f"{p['title']} | ${p['price']} | Rating: {p['rating']}")

print("\n--- Laptops Category ---")

url = "https://dummyjson.com/products/category/laptops"
response = requests.get(url)

data = response.json()
laptops = data["products"]

for p in laptops:
    print(f"{p['title']} | ${p['price']}")

print("\n--- POST Request (Simulated) ---")

url = "https://dummyjson.com/products/add"

new_product = {
    "title": "My Custom Product",
    "price": 999,
    "category": "electronics",
    "description": "A product I created via API"
}

response = requests.post(url, json=new_product)

print(response.json())

print("\n--- Safe Divide ---")

def safe_divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return "Error: Cannot divide by zero"
    except TypeError:
        return "Error: Invalid input types"

print(safe_divide(10, 2))
print(safe_divide(10, 0))
print(safe_divide("ten", 2))

print("\n--- Safe File Reader ---")

def read_file_safe(filename):
    try:
        with open(filename, "r", encoding="utf-8") as file:
            return file.read()
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found.")
    finally:
        print("File operation attempt complete.")

# test
print(read_file_safe("python_notes.txt"))
print(read_file_safe("ghost_file.txt"))

print("\n--- Robust API Call ---")

try:
    url = "https://dummyjson.com/products?limit=5"
    response = requests.get(url, timeout=5)
    data = response.json()

    for p in data["products"]:
        print(p["title"])

except requests.exceptions.ConnectionError:
    print("Connection failed. Please check your internet.")
except requests.exceptions.Timeout:
    print("Request timed out. Try again later.")
except Exception as e:
    print("Error:", e)

print("\n--- Product Lookup ---")

while True:
    user_input = input("Enter product ID (1-100) or 'quit': ")

    if user_input.lower() == "quit":
        break

    if not user_input.isdigit():
        print("Invalid input. Enter a number.")
        continue

    product_id = int(user_input)

    if product_id < 1 or product_id > 100:
        print("Enter ID between 1 and 100.")
        continue

    try:
        url = f"https://dummyjson.com/products/{product_id}"
        response = requests.get(url, timeout=5)

        if response.status_code == 404:
            print("Product not found.")
        else:
            data = response.json()
            print(f"{data['title']} | ${data['price']}")

    except requests.exceptions.ConnectionError:
        print("Connection failed.")
    except requests.exceptions.Timeout:
        print("Request timed out.")
    except Exception as e:
        print("Error:", e)

print("\n--- Error Logging ---")

from datetime import datetime

def log_error(message):
    with open("error_log.txt", "a", encoding="utf-8") as file:
        time = datetime.now()
        file.write(f"[{time}] {message}\n")


# 1. Trigger Connection Error
try:
    requests.get("https://this-host-does-not-exist-xyz.com/api", timeout=3)
except Exception as e:
    log_error(f"ERROR in fetch_products: {type(e).__name__} - {e}")


# 2. Trigger HTTP error (404)
try:
    url = "https://dummyjson.com/products/999"
    response = requests.get(url)

    if response.status_code != 200:
        log_error(f"ERROR in lookup_product: HTTPError - {response.status_code} Not Found for product ID 999")

except Exception as e:
    log_error(f"ERROR: {e}")


# Read and print log file
print("\n--- Log File Content ---")
with open("error_log.txt", "r", encoding="utf-8") as file:
    print(file.read())