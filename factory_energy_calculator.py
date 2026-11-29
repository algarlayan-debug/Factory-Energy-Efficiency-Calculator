
def calculate_energy(power_watts, quantity, hours_per_day, days_per_month):
    energy_kwh = (power_watts * quantity * hours_per_day * days_per_month) / 1000
    return energy_kwh


def calculate_cost(energy_kwh, rate):
    cost = energy_kwh * rate
    return cost


def main():
    print("FACTORY ENERGY EFFICIENCY CALCULATOR")
    print("------------------------------------")

    rate = float(input("Enter electricity rate (SAR per kWh): "))
    while rate <= 0:
        print("Rate must be greater than zero.")
        rate = float(input("Enter electricity rate (SAR per kWh): "))

    number_of_devices = int(input("Enter number of device types: "))
    while number_of_devices <= 0:
        print("Enter at least one device.")
        number_of_devices = int(input("Enter number of device types: "))

    total_energy = 0
    total_cost = 0
    highest_device = ""
    highest_energy = -1

    for i in range(number_of_devices):
        print("\nDevice", i + 1)
        device_name = input("Enter device name: ")
        power = float(input("Power rating in watts: "))
        quantity = int(input("Number of units: "))
        hours = float(input("Operating hours per day: "))
        days = int(input("Operating days per month: "))

        while power <= 0 or quantity <= 0 or hours < 0 or hours > 24 or days < 1 or days > 31:
            print("Invalid values. Power and quantity must be positive,")
            print("hours must be from 0 to 24, and days must be from 1 to 31.")
            power = float(input("Power rating in watts: "))
            quantity = int(input("Number of units: "))
            hours = float(input("Operating hours per day: "))
            days = int(input("Operating days per month: "))

        energy = calculate_energy(power, quantity, hours, days)
        cost = calculate_cost(energy, rate)

        print("Monthly energy:", round(energy, 2), "kWh")
        print("Estimated monthly cost:", round(cost, 2), "SAR")

        total_energy += energy
        total_cost += cost

        if energy > highest_energy:
            highest_energy = energy
            highest_device = device_name

    print("\nFACTORY SUMMARY")
    print("--------------------------")
    print("Total monthly energy:", round(total_energy, 2), "kWh")
    print("Total estimated monthly cost:", round(total_cost, 2), "SAR")
    print("Highest energy-consuming device:", highest_device)
    print("Its monthly energy use:", round(highest_energy, 2), "kWh")

    if total_energy > 10000:
        print("Usage level: High")
    elif total_energy > 3000:
        print("Usage level: Medium")
    else:
        print("Usage level: Low")


main()
