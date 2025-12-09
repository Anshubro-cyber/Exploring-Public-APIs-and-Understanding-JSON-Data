import requests

def get_cat_fact():
    """Fetch a random cat fact from the Cat Facts API."""
    url = "https://catfact.ninja/fact"
    response = requests.get(url)

    if response.status_code == 200:
       
        print(f"Full JSON Response: {response.json()}")

        fact_data = response.json()
        return fact_data["fact"]
    else:
        return "Failed to retrieve cat fact."


def main():
    print("🐱 Welcome to the Random Cat Fact Generator! 🐱")

    while True:
        user_input = input("Press Enter for a new cat fact, or type 'q'/'exit' to quit: ").strip().lower()

        if user_input in ("q", "exit"):
            print("Goodbye!")
            break

        cat_fact = get_cat_fact()
        print(f"\nCat Fact: {cat_fact}\n")


if __name__ == "__main__":
    main()
