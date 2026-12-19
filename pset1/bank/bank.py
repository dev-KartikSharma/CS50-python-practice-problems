def main():
    greeting = input("Greeting:")
    print(f"${value(greeting)}")

def value(greeting: str):
    normalized = greeting.lower()
    if normalized.startswith("hello"):
        return 0
    if normalized.startswith("h"):
        return 20
    else:
        return 100

if __name__ == "__main__":
    main()