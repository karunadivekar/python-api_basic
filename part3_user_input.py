import requests


def get_user_info():
    """Fetch user info based on user input."""
    print("=== User Information Lookup ===\n")

    user_id = input("Enter user ID (1-10): ").strip()

    if not user_id.isdigit() or not (1 <= int(user_id) <= 10):
        print("Invalid user ID. Please enter a number between 1 and 10.")
        return

    url = f"https://jsonplaceholder.typicode.com/users/{user_id}"

    try:
        response = requests.get(url)
        response.raise_for_status()

        data = response.json()
        print(f"\n--- User #{user_id} Info ---")
        print(f"Name: {data['name']}")
        print(f"Email: {data['email']}")
        print(f"Phone: {data['phone']}")
        print(f"Website: {data['website']}")

    except requests.exceptions.RequestException:
        print("Error fetching user data.")


def search_posts():
    """Search posts by user ID."""
    print("\n=== Post Search ===\n")

    user_id = input("Enter user ID to see their posts (1-10): ").strip()

    if not user_id.isdigit() or not (1 <= int(user_id) <= 10):
        print("Invalid user ID.")
        return

    url = "https://jsonplaceholder.typicode.com/posts"
    params = {"userId": user_id}

    try:
        response = requests.get(url, params=params)
        response.raise_for_status()

        posts = response.json()

        if posts:
            print(f"\n--- Posts by User #{user_id} ---")
            for i, post in enumerate(posts, 1):
                print(f"{i}. {post['title']}")
        else:
            print("No posts found.")

    except requests.exceptions.RequestException:
        print("Error fetching posts.")


def get_crypto_price():
    """Fetch cryptocurrency price based on user input."""
    print("\n=== Cryptocurrency Price Checker ===\n")

    print("Available coins: btc-bitcoin, eth-ethereum, doge-dogecoin")
    coin_id = input("Enter coin ID: ").lower().strip()

    url = f"https://api.coinpaprika.com/v1/tickers/{coin_id}"

    try:
        response = requests.get(url)
        response.raise_for_status()

        data = response.json()
        price_usd = data['quotes']['USD']['price']
        change_24h = data['quotes']['USD']['percent_change_24h']

        print(f"\n--- {data['name']} ({data['symbol']}) ---")
        print(f"Price: ${price_usd:,.2f}")
        print(f"24h Change: {change_24h:+.2f}%")

    except requests.exceptions.RequestException:
        print("Coin not found or API error.")


def main():
    """Main menu for the program."""
    print("=" * 40)
    print("  Dynamic API Query Demo")
    print("=" * 40)

    while True:
        print("\nChoose an option:")
        print("1. Look up user info")
        print("2. Search posts by user")
        print("3. Check crypto price")
        print("4. Exit")

        choice = input("\nEnter choice (1-4): ").strip()

        if choice == "1":
            get_user_info()
        elif choice == "2":
            search_posts()
        elif choice == "3":
            get_crypto_price()
        elif choice == "4":
            print("\nGoodbye!")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
