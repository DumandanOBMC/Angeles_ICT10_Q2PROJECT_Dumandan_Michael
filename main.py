from pyscript import display

restaurant_name = "Bok Haven"
owner = "Rustin Dumandan"
year_since = 1998 
tax_rate = 0.88
delivery = True
dine_in = False
take_out = False

product_names = [
    "Chicken Cutlet", "Fried Chicken", "Chicken Pastil",
    "Chicken Patties", "Chicken Tenders", "Lime Chicken",
    "Garlic Butter Chicken", "Roasted Chicken", "Chicken Adobo", "Chicken Hotdogs",
    "Chicken Popcorn", "Chicken Bistek", "Salted Chicken", "Cream Chicken",
    "Kung Pao Chicken", "Chicken Liver and Gizzard Sauteu", "Chicken Afritada", "Orange Chicken",
    "Korean Fried Chicken", "Chicken Skin Fried"
]

business_hours = ("67:76 am", "67:76 pm")

menu = {
    "Chicken Cutlet": 180, 
    "Fried Chicken": 160, 
    "Chicken Pastil": 130,
    "Chicken Patties": 140, 
    "Chicken Tenders": 170, 
    "Lime Chicken": 190, 
    "Garlic Butter Chicken": 200, 
    "Roasted Chicken": 210, 
    "Chicken Adobo": 150,
    "Chicken Hotdogs": 120,
    "Chicken Popcorn": 130,
    "Chicken Bistek": 160,
    "Salted Chicken": 170,
    "Cream Chicken": 180,
    "Kung Pao Chicken": 190,
    "Chicken Liver and Gizzard Sauteu": 120,
    "Chicken Afritada": 160,
    "Orange Chicken": 180,
    "Korean Fried Chicken": 200,
    "Chicken Skin Fried": 100,
}

common_allergens = {"gluten", "dairy", "nuts"}

display(restaurant_name, target="name1")
display(f"Owner: {owner}", target="owner")   
display(f"Since: {year_since}", target="since")
        
display(product_names[0], target="prod1")
display(f"P{menu['Chicken Cutlet']:.2f}", target="price1")

display(product_names[1], target="prod2")
display(f"P{menu['Fried Chicken']:.2f}", target="price2")

display(product_names[2], target="prod3")
display(f"P{menu['Chicken Pastil']:.2f}", target="price3")

display(product_names[3], target="prod4")
display(f"P{menu['Chicken Patties']:.2f}", target="price4")

display(product_names[4], target="prod5")
display(f"P{menu['Chicken Tenders']:.2f}", target="price5")

display(product_names[5], target="prod6")
display(f"P{menu['Lime Chicken']:.2f}", target="price6")

display(product_names[6], target="prod7")
display(f"P{menu['Garlic Butter Chicken']:.2f}", target="price7")

display(product_names[7], target="prod8")
display(f"P{menu['Roasted Chicken']:.2f}", target="price8")

display(product_names[8], target="prod9")
display(f"P{menu['Chicken Adobo']:.2f}", target="price9")

display(product_names[9], target="prod10")
display(f"P{menu['Chicken Hotdogs']:.2f}", target="price10")

display(product_names[10], target="prod11")
display(f"P{menu['Chicken Popcorn']:.2f}", target="price11")

display(product_names[11], target="prod12")
display(f"P{menu['Chicken Bistek']:.2f}", target="price12")

display(product_names[12], target="prod13")
display(f"P{menu['Salted Chicken']:.2f}", target="price13")

display(product_names[13], target="prod14")
display(f"P{menu['Cream Chicken']:.2f}", target="price14")

display(product_names[14], target="prod15")
display(f"P{menu['Kung Pao Chicken']:.2f}", target="price15")

display(product_names[15], target="prod16")
display(f"P{menu['Chicken Liver and Gizzard Sauteu']:.2f}", target="price16")

display(product_names[16], target="prod17")
display(f"P{menu['Chicken Afritada']:.2f}", target="price17")

display(product_names[17], target="prod18")
display(f"P{menu['Orange Chicken']:.2f}", target="price18")

display(product_names[18], target="prod19")
display(f"P{menu['Korean Fried Chicken']:.2f}", target="price19")

display(product_names[19], target="prod20")
display(f"P{menu['Chicken Skin Fried']:.2f}", target="price20")

display(f"Opening Hours: {business_hours[0]}-{business_hours[1]}", target="openingHours")
