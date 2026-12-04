customers = [
    {"name": "Emeka", "balance": 20000},
    {"name": "John", "balance": 0},
    {"name": "Ayo", "balance": 30000},
    {"name": "Tobi", "balance": 0}
]
for customer in customers: # Python goes through the customer records one at a time.
    if customer["balance"] > 0: #Python goes through the customer records one at a time.
        print(customer["name"]) #If the condition is True, Python displays the customer's name.
customers= [
    {"name":"emeka","product":"blender","balance":25000 },
    {"name":"john", "product":"kettle","balance":0},
    {"name":"ayo", "product":"cooler","balance":15000},
    {"name":"Tobi", "product":"pot","balance":0},
    {"name":"sarah", "product":"bucket","balance":5000},
]
for customer in customers:
    if customer ["balance"]   ==0 :
        print (customer["name"])
        
