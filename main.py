import copy

# ==============================
# 1. INITIAL DATA (Nested Dictionary)
# ==============================

products = {
    201: {"name": "Laptop", "price": 80000, "stock": 5},
    202: {"name": "Mouse", "price": 800, "stock": 20},
    203: {"name": "Keyboard", "price": 1500, "stock": 10}
}

print("\nInitial Products:")
print(products)

# ==============================
# 2. DICTIONARY METHODS
# ==============================

# Add new product
products[204] = {"name": "Headphone", "price": 2500, "stock": 15}

# Update stock
products[201]["stock"] -= 1

# Safe access
print("\nSearching Product ID 300:")
print(products.get(300, "Product not found"))

# Remove product
products.pop(202)

print("\nProducts after add, update, remove:")
print(products)

# ==============================
# 3. DICTIONARY COMPREHENSION
# ==============================

# Create price list
price_list = {
    pid: info["price"]
    for pid, info in products.items()
}

print("\nPrice List (Dictionary Comprehension):")
print(price_list)

# ==============================
# 4. CHOOSING RIGHT DATA STRUCTURE
# ==============================
# Dictionary chosen for fast product ID lookup

# ==============================
# 5. DATA STRUCTURE COMPARISON
# ==============================

print("\nData Structure Comparison:")
print("Product ID 201 in dictionary:", 201 in products)

product_id_list = [201, 202, 203]
print("Product ID 201 in list:", 201 in product_id_list)

# ==============================
# 6. MEMORY BEHAVIOR (Reference Sharing)
# ==============================

backup_products = products
backup_products[201]["stock"] = 0

print("\nMemory Behavior:")
print("Original stock after backup change:", products[201]["stock"])

# ==============================
# 7. MUTABLE VS IMMUTABLE
# ==============================

# Immutable
product_id = 201
product_id = 300   # new object created

# Mutable
products[201]["price"] = 78000

print("\nMutable vs Immutable:")
print("Updated price:", products[201]["price"])

# ==============================
# 8. COPYING OBJECTS
# ==============================

products_copy = products.copy()

# ==============================
# 9. SHALLOW COPY
# ==============================

shallow_backup = copy.copy(products)
shallow_backup[201]["price"] = 90000

print("\nShallow Copy Effect:")
print("Original price after shallow copy:", products[201]["price"])

# ==============================
# 10. DEEP COPY
# ==============================

deep_backup = copy.deepcopy(products)
deep_backup[201]["price"] = 75000

print("\nDeep Copy Effect:")
print("Original price after deep copy:", products[201]["price"])

# ==============================
# FINAL DISPLAY
# ==============================

print("\nFinal Data:")
print("Original Products:", products)
print("Shallow Backup:", shallow_backup)
print("Deep Backup:", deep_backup)
