month=(input("Enter the Month :")).strip().lower()
match month:
    case m if m in ["january","march","may","july","august","december","october"]:
        print(f"{month.capitalize()} - 31 Days")

    case m if m in ["april","june","september","november"]:
        print(f"{month.capitalize()} - 30 Days")

    case "febuary":
        print(f"{month.capitalize()} - 28 or 29 Days")

    case _:
        print("invalid Month")
