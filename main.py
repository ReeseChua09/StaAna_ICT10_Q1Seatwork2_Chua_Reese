from pyscript import display
# Shop details




# TITLES
shop_name = "Starlight Store"
owner_name = "Reese Chua"
slogan_message = "be the star of your story~"




# origin
originated = 2009




# Rough business estimations
tax_rate = 0.10  # 10% tax
clay_price = 95.00 # PHP 95 per 1kg
mark_up_price = 0.80 # 80% roughly in line with the economy (hopefully)
service_price = 0.80 # 80% for all the time it took to make
profit = 1.0 # 100% avoid loss




# Common Questions
has_delivery = True
can_be_returned = False
is_customizable = True
has_online_store = True




# Product names
figurine_names = ["Kuromi Figurine", "My Melody Figurine", "Cinnamoroll Figurine"]
plush_toys = ["Pochacco Plush", "Keroppi Plush"]




# Time details
opening_closing_hours = ("2:00 PM", "9:00 PM")
break_time = ("5:30 PM","6:30" )




# Prices (expensive, I know)
products = {
    "Kuromi Figurine": 180.00,
    "My Melody Figurine": 170.00,
    "Cinnamoroll Figurine": 170.00,
    "Pochacco Plush": 140.00,
    "Keroppi Plush": 140.00
}




# expenses
materials_used = {"clay", "glue", "cotton", "yarn", "buttons", "water", "tissue"}




# Displaying the shop information
display(shop_name, target="name1")
display(f"~{slogan_message}", target="slogan")
display(f"Originated {originated}", target="origin")
display(f"Choose Your Sanrio Buddy!", target="heading1")




# Display the product names
display("Kuromi Figurine", target="prod1")
display(f"₱{products['Kuromi Figurine']:.2f}", target="price1")
display("My Melody Figurine", target="prod2")
display(f"₱{products['My Melody Figurine']:.2f}", target="price2")
display("Cinnamoroll Figurine", target="prod3")
display(f"₱{products['Cinnamoroll Figurine']:.2f}", target="price3")
display("Pochacco Plush", target="prod4")
display(f"₱{products['Pochacco Plush']:.2f}", target="price4")
display("Keroppi Plush", target="prod5")
display(f"₱{products['Keroppi Plush']:.2f}", target="price5")




# Display additional information
display(f"Open: {opening_closing_hours [0]} - {opening_closing_hours[1]}", target="opening_closing_Hours")








# Display order type
display(f"Available Products Online", target="availability")
