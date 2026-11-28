#just substracting discount 2 - 99
'''def apply_discount(price, discount=10):
    if discount <= 0 or discount >= 100:
        return "Descount rejected"
    else:
        return price - discount'''

#discount percentage substracting
def apply_discount(price, discount=10):
    discount_price = price * discount / 100

    if discount <= 0 or discount >= 100:
        return "Descount rejected"
    else:
        print("MRP:", price)
        print(f"Discount of -Rs.{discount_price}")
        return f"Your Total:{price - discount_price}\n"
    
print(apply_discount(500))
print(apply_discount(500, 15))

