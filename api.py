# Import required libraries
# requests → used to call APIs
# tabulate → used to display data in table format
import requests
from tabulate import tabulate


# ---------------- API INTERFACE DEMO ----------------
def define_api_interface():
    """
    This function explains what an API is and what this demo does.
    """
    print("\n--- Defining API Interface ---")
    print("This demo shows example API calls using public APIs.")


# ---------------- REMOTE API EXAMPLES ----------------
def remote_api_example():
    """
    This function demonstrates calling multiple real-world APIs.
    """
    print("\n--- Remote API Examples ---")

    # 1️⃣ Agify API – predicts age based on name
    try:
        response = requests.get("https://api.agify.io?name=michael", timeout=10)
        response.raise_for_status()  # Raises error for bad response
        data = response.json()       # Convert response to JSON
        print("\nAgify API Response:")
        print(tabulate(data.items(), headers=["Field", "Value"]))
    except Exception as e:
        print("Agify API Error:", e)

    # 2️⃣ CoinGecko API – fetch Bitcoin price in USD
    try:
        response = requests.get(
            "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=usd",
            timeout=10
        )
        response.raise_for_status()
        crypto_data = response.json()
        print("\nBitcoin Price (USD):")
        print(tabulate(crypto_data["bitcoin"].items(),
                       headers=["Currency", "Price"]))
    except Exception as e:
        print("CoinGecko API Error:", e)

    # 3️⃣ COVID-19 API – global cases and deaths
    try:
        response = requests.get("https://disease.sh/v3/covid-19/all", timeout=10)
        response.raise_for_status()
        covid_data = response.json()
        print(
            f"\nCOVID-19 Global Cases: {covid_data['cases']:,} | "
            f"Deaths: {covid_data['deaths']:,}"
        )
    except Exception as e:
        print("COVID API Error:", e)


# ---------------- COMMAND LINE API ----------------
def api_from_command_line():
    """
    This function takes user input and fetches data dynamically.
    """
    print("\n--- API From Command Line ---")
    try:
        # Ask user for post ID
        post_id = int(input("Enter a post ID (1–100): "))

        # API URL using user input
        url = f"https://jsonplaceholder.typicode.com/posts/{post_id}"

        # Fetch data
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        post = response.json()

        # Display result
        print("\nPost Details:")
        print(tabulate(post.items(), headers=["Field", "Value"]))

    except ValueError:
        print("Please enter a valid number.")
    except Exception as e:
        print("Post API Error:", e)


# ---------------- API LIMITS DEMO ----------------
def api_limits_example():
    """
    This function explains API rate limits concept.
    """
    print("\n--- API Limits Example ---")

    max_requests = 5
    current_requests = 3

    print(f"Max requests per minute: {max_requests}")

    if current_requests < max_requests:
        print("You can make more requests.")
    else:
        print("Rate limit reached. Please wait.")


# ---------------- SPA HTML CREATION ----------------
def api_for_js_spa():
    """
    This function creates a JavaScript SPA (HTML file)
    that fetches live Bitcoin price using an API.
    """
    print("\n--- Creating JavaScript SPA ---")

    html_content = """<!DOCTYPE html>
<html>
<head>
    <title>SPA API Demo</title>
</head>
<body>

<h2>Bitcoin Price in USD</h2>
<div id="price">Loading...</div>

<script>
// Fetch Bitcoin price using CoinGecko API
fetch('https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=usd')
  .then(response => response.json())
  .then(data => {
      document.getElementById('price').innerText =
          'Bitcoin Price USD: ' + data.bitcoin.usd;
  })
  .catch(error => {
      document.getElementById('price').innerText = 'Error fetching data';
  });
</script>

</body>
</html>
"""

    # Write HTML content to file
    with open("spa_api_demo.html", "w", encoding="utf-8") as file:
        file.write(html_content)

    print("SPA file created: spa_api_demo.html")


# ---------------- MAIN PROGRAM ----------------
# This block runs only when the file is executed directly
if __name__ == "__main__":
    print("\n===== REAL-TIME API INTEGRATION DEMO =====")

    define_api_interface()       # Step 1: API introduction
    remote_api_example()         # Step 2: Remote API calls
    api_from_command_line()      # Step 3: User input API
    api_limits_example()         # Step 4: Rate limit demo
    api_for_js_spa()             # Step 5: SPA creation

    print("\n===== DEMO COMPLETED =====")
