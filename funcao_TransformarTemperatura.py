def celsius_to_fahrenheit(celsius):
    """Convert Celsius to Fahrenheit."""
    return (celsius * 9/5) + 32

def fahrenheit_to_celsius(fahrenheit):
    """Convert Fahrenheit to Celsius."""
    return (fahrenheit - 32) * 5/9

print("Escolha a opção de conversão:")
print("1. Celsius para Fahrenheit")
print("2. Fahrenheit para Celsius")

choice = input("Digite o número da opção desejada: ")

if choice == '1':
    celsius = float(input("Digite a temperatura em Celsius: "))
    fahrenheit = celsius_to_fahrenheit(celsius)
    print(f"{celsius} graus Celsius equivalem a {fahrenheit:.2f} graus Fahrenheit.")
elif choice == '2':
    fahrenheit = float(input("Digite a temperatura em Fahrenheit: "))
    celsius = fahrenheit_to_celsius(fahrenheit)
    print(f"{fahrenheit} graus Fahrenheit equivalem a {celsius:.2f} graus Celsius.")
else:
    print("Opção inválida. Por favor, escolha 1 ou 2.")

