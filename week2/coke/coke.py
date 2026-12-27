def main():

    amount = 50

    while amount > 0:
        coin = int(input("Insert Coin: "))
        amount = amount - coin

        if amount > 0:
            print(f"Amount Due: {amount}")

    if amount < 0:
        print(f"Chnage Owed: {amount * -1}")
    else:
        print(f"Change Owed: 0")


main()
