def celsius_para_fahrenheit(celsius: float):
    resultado = (celsius * 9/5) + 32
    return f"{celsius}°C = {resultado}°F"

def fahrenheit_para_celsius(fahrenheit: float):
    resultado = (fahrenheit - 32) * 5/9
    return f"{fahrenheit}°F = {resultado:.2f}°C"