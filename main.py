MENU = {
    "espresso": {
        "ingredients": {
            "water": 50,
            "coffee": 18,
        },
        "cost": 1.5,
    },
    "latte": {
        "ingredients": {
            "water": 200,
            "milk": 150,
            "coffee": 24,
        },
        "cost": 2.5,
    },
    "cappuccino": {
        "ingredients": {
            "water": 250,
            "milk": 100,
            "coffee": 24,
        },
        "cost": 3.0,
    }
}

profit=0
resources = {
    "water": 300,
    "milk": 200,
    "coffee": 100,
}

def resources_sufficient(suff_ingredients):
    for item in suff_ingredients:
        if suff_ingredients[item]>resources[item]:
            print(f"Sorry  there is not enough {item}")
            return False
    return True

def process_coins():
    print("Please enter coins")
    quarters=int(input("How many quarters you have? "))
    dimes=int(input("How many dimes you have? "))
    nickels=int(input("How many nickels you have? "))
    penies=int(input("How many pennies you have? "))
    total_amount=(quarters*0.25)+(dimes*0.10)+(nickels*0.05)+(penies*0.01)
    return total_amount

def transaction_process(payment, cost):
    if payment>=cost:
        return True
    else:
        print(f"Sorry ${payment} is  not enough money. Money refunded.")
        return False

def resources_after_coffee(ingredients):
    for item in ingredients:
        resources[item]-=ingredients[item]


is_on = True
change=0
while True:
    choice=input("What would you like to have? (espresso/latte/cappuccino):")
    if choice=="off":
        is_on=False
    elif choice=="report":
        print(f"water: {resources['water']}")
        print(f"milk: {resources['milk']}")
        print(f"coffee: {resources['coffee']}")
        print(f"money:${profit}")
    else:
        drink=MENU[choice]
        if resources_sufficient(drink["ingredients"]):
            payment=process_coins()
            if transaction_process(payment, drink["cost"]):
                resources_after_coffee(drink["ingredients"])
                change=round(payment-drink["cost"],2)
                print(f"her is your change ${change}")
                profit+=drink["cost"]
                print(f"Here is your {choice}")