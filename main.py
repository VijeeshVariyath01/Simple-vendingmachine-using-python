
##defined fixed item

milk_price = 50
curd_price = 30


## invite the customer

print("Welcome to the vending mechine")

## item selection

item = input("Would you like to buy milk or curd or both :")
item = item.lower()





##if condition(for items)

if item == 'milk':
    print("Thank you for the selection")
         
    ##Quantity
    milk_qty = int(input("Kindly enter the quantity in liters :"))
    ##price calculation
    milk_cost = milk_price*milk_qty
    print("Your milk charge is :",milk_cost)
    customer_paid = int(input("Kindly enter the amount to be paid :"))
    ## compare the milkcost and entered amount 
    if customer_paid == milk_cost:
        print("Thank you, Please collect",item)
elif item == 'curd':
        print("Thank you for the selection")
        curd_qty = int(input("Kindly enter the quantity in liters :"))
        curd_cost = curd_price*curd_qty
        print("Your curd charge is :",curd_cost)
        customer_paid = int(input("Kindly enter the amound to be paid :"))
        if customer_paid == curd_cost:
             print("Thank you,Please collect your",item)  
        else:
             print("Wrong entry,please check") 

elif item == 'both':
     print("Thank you for the selection")
     milk_qty = int(input("Please enter the milk quantity in liters :"))
     milk_cost = milk_price*milk_qty
     curd_qty = int(input("Please enter the curd quantity in liters :"))
     curd_cost = curd_price*curd_qty
     total_cost = milk_cost+curd_cost
     print("Your total charge is :",total_cost)
     customer_paid = int(input("Kindly enter the amount to be paid :"))
     if customer_paid == total_cost:
          print("Thank you,Please collect your items")
     else:
        
          print("Wrong entry,please check")  
else:
     print("I dont know your entry,Please check again")               
                       

