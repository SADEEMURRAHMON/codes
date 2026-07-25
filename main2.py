from tools.util import (
    is_even, is_odd, get_max, get_min, average, reverse, 
    vowels, palindrome, fahrenheit_to_celsius, 
    celsius_to_fahrenheit, kg_to_pound, pound_to_kg
)

def main():
    while True:
        print("\n--- Utility Program Menu ---")
        print("1. Check Even | 2. Check Odd | 3. Get Max | 4. Get Min")
        print("5. Average | 6. Reverse String | 7. Vowel Count | 8. Palindrome")
        print("9. F to C | 10. C to F | 11. KG to LB | 12. LB to KG | 0. Exit")
        
        choice = input("Select an option (0-12): ")
        
        if choice == '0':
            break
        
        try:
            if choice == '1':
                val = int(input("Enter a number: "))
                print(f"Result: {is_even(val)}")
            elif choice == '2':
                val = int(input("Enter a number: "))
                print(f"Result: {is_odd(val)}")
            elif choice == '3':
                nums = [float(x) for x in input("Enter numbers separated by space: ").split()]
                print(f"Max: {get_max(nums)}")
            elif choice == '4':
                nums = [float(x) for x in input("Enter numbers separated by space: ").split()]
                print(f"Min: {get_min(nums)}")
            elif choice == '5':
                nums = [float(x) for x in input("Enter numbers separated by space: ").split()]
                print(f"Average: {average(nums)}")
            elif choice == '6':
                s = input("Enter a string: ")
                print(f"Reversed: {reverse(s)}")
            elif choice == '7':
                s = input("Enter a string: ")
                print(f"Vowel Count: {vowels(s)}")
            elif choice == '8':
                s = input("Enter a string: ")
                print(f"Is Palindrome: {palindrome(s)}")
            elif choice == '9':
                f = float(input("Enter °F: "))
                print(f"Result: {fahrenheit_to_celsius(f):.2f}°C")
            elif choice == '10':
                c = float(input("Enter °C: "))
                print(f"Result: {celsius_to_fahrenheit(c):.2f}°F")
            elif choice == '11':
                kg = float(input("Enter kg: "))
                print(f"Result: {kg_to_pound(kg):.2f} lb")
            elif choice == '12':
                lb = float(input("Enter lb: "))
                print(f"Result: {pound_to_kg(lb):.2f} kg")
            else:
                print("Invalid choice, please try again.")
        except ValueError:
            print("Invalid input! Please enter numbers where required.")

if __name__ == "__main__":
    main()