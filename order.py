from pyscript import document                    

def create_order(e):

    name = document.getElementById("name").value 
    address = document.getElementById("address").value
    contact = document.getElementById("contact").value 

    items = {
        "chicken_cutlet": 180,
        "fried_chicken": 160,
        "chicken_pastil": 130,
        "chicken_patties": 140,
        "chicken_tenders": 170,
        "lime_chicken": 190,
        "garlic_butter": 200,
        "roasted_chicken": 210,                                         
        "adobo": 150,                                           
        "hotdogs": 120,
        "popcorn": 130,
        "bistek": 160,
        "salted": 170,
        "cream": 180,
        "kungpao": 190,
        "livergizzard": 120,
        "afritada": 160,
        "orange": 180,
        "korean": 200,
        "chickenskin": 100
    }

    total = 0
    for item_id, price in items.items(): 
        checkbox = document.getElementById(item_id) 
        if checkbox.checked: 
            total += price 


    document.getElementById("summary-name").innerText = name if name else "[Name]"
    document.getElementById("summary-address").innerText = address if address else "[Address]"
    document.getElementById("summary-contact").innerText = contact if contact else "[Contact]"
    document.getElementById("summary-total").innerText = f"{total:.2f}"
