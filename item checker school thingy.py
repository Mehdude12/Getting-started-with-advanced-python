items = ["thing to hold everything else(pencil box)", "thing to input penicilin and stabby mcstab(nbk)",
         "reverser of penicilin(eraser)", "thing to stab with(pen)", "penicilin"]
stock = [69, 67, 66, 65, 62]

inventory = {item: count for item, count in zip(items, stock)}
print(inventory)

in_stok_items = [item for item in items if inventory[item] > 65]
print(in_stok_items)  # print karo

chosen_item = input(
    "Which item do you wanna buy (please say penicilin not pencil): ")
if chosen_item not in inventory or inventory[chosen_item] < 65:
    print("OUT OF STOCK AND GET OUT")
    exit()
prizes = [10, 5, 40, 15, 20]
mark_up = int(input("Please enter the markup account HERE: "))

make_a_variable = list(map(lambda p: p + mark_up, prizes))
print(make_a_variable)

item_index = items.index(chosen_item)
chosen_prize = make_a_variable[item_index]
print(f"prize of {chosen_item} after markup {chosen_prize}")

inventory[chosen_item] = inventory[chosen_item] - 1
print(f"{chosen_item}, purchased, remaining stock, {inventory[chosen_item]}")
