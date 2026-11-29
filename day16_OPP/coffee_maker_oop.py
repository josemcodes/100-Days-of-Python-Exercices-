from menu import Menu
from coffee_maker import CoffeeMaker
from money_machine import MoneyMachine

menu = Menu()
coffee_maker = CoffeeMaker()
money_machine = MoneyMachine()

is_on = True

while is_on:
    options = menu.get_items()
    ask = input(f"Choose your coffee ({options}): ").lower()
    if ask == "off":
        is_on = False
    elif ask == "report":
        coffee_maker.report()
        money_machine.report()
    else:
        drink = menu.find_drink(ask)
        if drink is not None:
            can_do = coffee_maker.is_resource_sufficient(drink)
            if can_do == True:
                payment_is_successful = money_machine.make_payment(drink.cost)
                if payment_is_successful == True:
                    coffee_maker.make_coffee(drink)


        