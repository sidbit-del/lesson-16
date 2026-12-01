def calculate_change(paid,price):
    change=paid-price
    return change

snack=input("enter a or b")
if snack=="a":
    snack_price=2
else:
 snack_price=4

print("hello the cost of the snack is",snack_price," coins/notes accepted are: 1$,2$,5$")

total_inserted=0
coins_inserted=0
while True:
    coin=int(input("enter a coin/note"))
    if coin!=1 and coin!=2 and coin!=5:
        print("note/coin not accepted")
        continue

    coins_inserted+=1
    total_inserted+=coin
    print("coins inserted so far:",coins_inserted)
    print("total money inserted so far:",total_inserted)
    if total_inserted>=snack_price:
        print("enough money inserted")
        break

change_due=calculate_change(total_inserted,snack_price)
if change_due==0:
    pass
else:
    print("change due:",change_due)

print("summary:")
print("snack price:",snack_price)
print("coins/notes inserted:",coins_inserted)
print("total paid:",total_inserted)
print("change given:",change_due)
print("thank you for buying")


