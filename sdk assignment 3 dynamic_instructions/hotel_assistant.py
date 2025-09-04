"""
Assignment 3  Dynamic Hotel Assistant
No API key required. Switch between multiple hotels and show info.
"""

# Hotel data
hotels = {
    "ocean_view": {
        "name": "Ocean View Resort",
        "location": "Karachi Beach",
        "rooms": 120,
    },
    "mountain_lodge": {
        "name": "Mountain Lodge",
        "location": "Murree Hills",
        "rooms": 80,
    }
}

# Function to get hotel info
def get_hotel_info(hotel_key):
    h = hotels.get(hotel_key)
    if not h:
        return "Hotel not found."
    return f"{h['name']} is located at {h['location']} with {h['rooms']} rooms."

# Main loop
if __name__ == "__main__":
    print("Hotel assistant running (type quit to exit)")
    print("Available hotels:", ", ".join(hotels.keys()))
    current_hotel = None

    while True:
        msg = input("You: ").lower()
        if msg == "quit":
            break

        # Switch hotel if mentioned
        for key in hotels:
            if key in msg:
                current_hotel = key
                print(">> Switched to:", hotels[key]["name"])
                break

        if not current_hotel:
            print("Mention a hotel name to start.")
            continue

        # Show info about current hotel
        print("Bot:", get_hotel_info(current_hotel))
