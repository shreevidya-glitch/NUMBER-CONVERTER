```python
print("===== NUMBER CONVERTER =====")

print("1. Binary")
print("2. Decimal")
print("3. Octal")
print("4. Hexadecimal")

choice = input("Enter the number type: ")
number = input("Enter the number: ")

try:
    if choice == "1":
        n = int(number, 2)

    elif choice == "2":
        n = int(number, 10)

    elif choice == "3":
        n = int(number, 8)

    elif choice == "4":
        n = int(number, 16)

    else:
        print("Invalid choice!")
        exit()

    print("\nBinary      :", bin(n)[2:])
    print("Decimal     :", n)
    print("Octal       :", oct(n)[2:])
    print("Hexadecimal :", hex(n)[2:].upper())

except:
    print("Invalid number!")
```
