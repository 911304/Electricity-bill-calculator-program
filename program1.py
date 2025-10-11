def calculate_electricity_bill(units_consumed):
  """
  Calculates the electricity bill based on units consumed at a rate of 5 per unit.

  Args:
    units_consumed: The number of electricity units consumed (integer or float).

  Returns:
    The total electricity bill amount (float).
  """
  cost_per_unit = 5
  total_bill = units_consumed * cost_per_unit
  return total_bill

# Get input from the user
try:
  units = float(input("Enter the number of units consumed: "))
  if units < 0:
    print("Units consumed cannot be negative. Please enter a valid number.")
  else:
    bill = calculate_electricity_bill(units)
    print(f"Your electricity bill for {units} units is: ₹{bill:.2f}")
except ValueError:
  print("Invalid input. Please enter a numerical value for units consumed.")
