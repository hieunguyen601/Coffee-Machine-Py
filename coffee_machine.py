print("Welcome to Henry's Coffee Shop")

drinks = {
    "espresso": {
        "ingredients": {
            "water": 150,
            "milk": 0,
            "coffee": 20
        },
        "cost": 2.0
    },
    "latte": {
        "ingredients": {
            "water": 200,
            "milk": 150,
            "coffee": 24
        },
        "cost": 3.0
    },
    "cappuccino": {
        "ingredients": {
            "water": 250,
            "milk": 100,
            "coffee": 24
        },
        "cost": 3.0
    }
}

profit = 0
resources = {
    "water": 1000,
    "milk": 1200,
    "coffee": 800
}

def ingredients_remaining(order_ingredients):
    for item in order_ingredients:
        if order_ingredients[item] >= resources[item]:
            print(f"Sorry! There is not enough {item}")
            return False
    return True

def processing_money():
    print("Pay for your coffee")
    total = 0
    total += int(input("How many quarters? ")) * 0.25
    total += int(input("How many dimes? ")) * 0.10
    total += int(input("How many nickles? ")) * 0.05
    total += int(input("How many pennies? ")) * 0.01
    return total

def transition_successful(payment_received, drink_cost):
    if payment_received > drink_cost:
        change = round(payment_received - drink_cost, 2)
        print(f"Here is your change {change}")
        global profit
        profit += drink_cost
        return True
    else:
        return False

def make_coffee(drink_name, order_ingredients):
    for item in order_ingredients:
        resources[item] -= order_ingredients[item]
    print(f"Here is your {drink_name}. Enjoy!")

is_on = True

while is_on:
    order = input("Would you like to order (espresso/latte/cappuccino) ")
    if order == "off":
        is_on = False
    elif order == "report":
        print(f"Water: {resources['water']}ml")
        print(f"Mil: {resources['milk']}ml")
        print(f"Coffee: {resources['coffee']}g")
        print(f"Money: ${profit}")
    else:
        drink = drinks[order]
        if ingredients_remaining(drink['ingredients']):
            payment = processing_money()
            if transition_successful(payment, drink["cost"]):
                make_coffee(drink, drink["ingredients"])
