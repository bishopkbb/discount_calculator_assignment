def calculate_discount(price, discount_percent):
    if discount_percent >= 20:
        discount_amount = price * (discount_percent / 100)
        final_price = price - discount_amount
        return final_price, discount_amount
    else: 
        return price, 0 # 0 means no discount applied

try:
    original_price = float(input("Enter the original price of the item: "))
    discount_percent = float(input("Enter the discount percentage: "))
    final_price, savings = calculate_discount(original_price, discount_percent)

    # Display result
    if savings > 0:
        print(f"\ Discount applied! You saved ₦{savings:.2f}")
        print(f" Your final price is: ₦{final_price:.2f}")
    else:
        print(f"\nℹ No discount applied. Price remains: ₦{final_price:.2f}")

except ValueError:
    print("\n⚠ Please enter valid numeric values for price and discount.")