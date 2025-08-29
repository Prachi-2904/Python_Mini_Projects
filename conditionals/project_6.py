seat_type = input("Enter seat type (sleeper/AC/general/luxury)").lower()

match seat_type:
    case "sleeper":
        print("Sleeper - No AC, beds available")
    case "ac":
        print("AC- Air conditioner, comfy ride")
    case "general":
        print("General-Cheapest option, no reservations")
    case "luxury":
        print("Luxury- premium seats with meals")
    case _:
        print("Invalid seat type")