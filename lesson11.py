def check_stock(product_name, quantity):
    if quantity < 25:
        print(product_name, "- Low stock")
    else:
        print(product_name, "- Stock is sufficient")


check_stock("Laptop", 50)
check_stock("Keyboard", 30)
check_stock("Mouse", 100)
check_stock("Printer", 20)