class InvalidQtyError(Exception):
    pass


class OutOfStockError(Exception):
    pass



def split_bill():
    try:
        total = float(input("enter total bill : "))
        people = int(input("enter number of people : "))
        share = total /people
    except ValueError: 
        print("please enter valid numbers only")
 
    except ZeroDivisionError:
        print("People count cannot be 0")

    else:
        print("Per person share : ", round(share, 2))

    finally: 

        print("Bill split\n")


def buy_item(stock,qty):
    if qty <= 0:
        raise InvalidQtyError("quantity must be at least 1")
    if qty >stock:
        raise OutOfStockError(f"only {stock} items left in stock")
    print(f"order placed for {qty} items \nremaining: {stock -qty}")


def check_product_price(prices, item):
    try:
        print(f"Price of {item}: {prices[item]}")
    except KeyError:
        print(f"'{item}' is not in price list.")


if __name__ == "__main__":
    split_bill()

    try:
        stock = int(input("Enter available stock: ").strip())
        qty = int(input("Enter quantity to buy: ").strip())
        buy_item(stock, qty)
    except ValueError:
        print("Stock/qty must be integer.")
    except (InvalidQtyError, OutOfStockError) as e:
        print("Order error:", e)

    price_list = {}
    try:
        n = int(input("\nHow many items in price list: ").strip())
    except ValueError:
        n = 0

    for i in range(n):
        item = input(f"Item {i + 1} name: ").strip().lower()
        try:
            price = float(input(f"Price for {item}: ").strip())
            price_list[item] = price
        except ValueError:
            print("Invalid price, skipped.")

    query = input("Search item price: ").strip().lower()
    check_product_price(price_list, query)