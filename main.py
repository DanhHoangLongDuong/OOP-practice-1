from menu import Menu
from coffee_maker import CoffeeMaker
from money_machine import MoneyMachine

menu = Menu()
coffeeMaker = CoffeeMaker()
moneyMachine = MoneyMachine()

while True:
    ordering = input(f"What would you like? ({menu.get_items()}): ")

    if ordering == "off":
        break

    elif ordering == "report":
        coffeeMaker.report()
        moneyMachine.report()

    elif ordering == "latte" or ordering =="espresso" or ordering == "cappuccino":
        drink = menu.find_drink(ordering)

        if coffeeMaker.is_resource_sufficient(drink) == True:
            processingCoin = moneyMachine.process_coins()
            checkingPayment = moneyMachine.make_payment(processingCoin)

            if checkingPayment == True:
                coffeeMaker.make_coffee(drink)

        

