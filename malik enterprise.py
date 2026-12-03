
# Malik Enterprise Recharge Card Discount System

# Get customer's details
customer_name = input("Enter customer name: ")
airtime_amount = float(input("Enter amount of airtime purchased: ₦"))

# Calculate discount
if airtime_amount > 5000 and airtime_amount < 10000:
    discount_rate = 0.05

elif airtime_amount >= 10000 and airtime_amount <= 15000:
    discount_rate = 0.10

elif airtime_amount > 15000 and airtime_amount <= 20000:
    discount_rate = 0.15

elif airtime_amount > 20000:
    discount_rate = 0.25

else:
    discount_rate = 0

# Calculate discount amount
discount_amount = airtime_amount * discount_rate

# Calculate final payment
amount_to_pay = airtime_amount - discount_amount

# Display results
print("\n===== MALIK ENTERPRISE =====")
print("Customer Name:", customer_name)
print("Airtime Amount: ₦", airtime_amount)
print("Discount Rate:", discount_rate * 100, "%")
print("Discount Amount: ₦", discount_amount)
print("Amount to Pay: ₦", amount_to_pay)
