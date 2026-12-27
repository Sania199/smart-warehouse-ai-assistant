def update_stock(current_stock, received_stock):
    new_stock = current_stock + received_stock
    return new_stock


current_stock = 70
received_stock = 20

updated_stock = update_stock(current_stock, received_stock)

print("Previous stock:", current_stock)
print("Received stock:", received_stock)
print("Updated stock:", updated_stock)