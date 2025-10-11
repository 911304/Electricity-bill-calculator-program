 def calculate_electricity_bill():
    """
    Calculates the electricity bill based on units consumed at Rs 5 per unit.
    """
    try:
        units = float(input("Enter the number of units consumed: "))

        if units < 0:
            print("Number of units cannot be negative. Please enter a valid number.")
            return

        rate_per_unit = 5  # Rs 5 per unit
        total_bill = units * rate_per_unit

        print(f"\n--- Electricity Bill ---")
        print(f"Units Consumed: {units:.2f}")
        print(f"Rate per Unit: Rs {rate_per_unit:.2f}")
        print(f"Total Bill: Rs {total_bill:.2f}")

    except ValueError:
        print("Invalid input. Please enter a numerical value for units consumed.")


calculate_electricity_bill()
