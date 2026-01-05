import requests
from tabulate import tabulate
import json


def define_api_interface():
    """
    Demonstrate defining an API interface.
    Shows endpoint URLs, supported methods, and data format.
    """
    print("\n--- Defining API Interface ---")
    api_url = "https://api.openweathermap.org/data/2.5/weather"
    supported_methods = ["GET"]
    print(f"API endpoint: {api_url}")
    print(f"Supported methods: {supported_methods}")


def remote_api_example():
    print("\n--- Remote API Examples ---")

    # -------- Agify API --------
    url_age = "https://api.agify.io/?name=michael"
    try:
        response = requests.get(url_age, timeout=5)
        response.raise_for_status()
        data = response.json()
        print("\nAgify API response (Predict Age):")
        print(tabulate(data.items(), headers=["Field", "Value"], tablefmt="grid"))
    except requests.exceptions.RequestException as e:
        print("Error fetching Agify API:", e)

    # -------- CoinGecko API --------
    url_crypto = "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=usd&x_cg_demo_api_key=CG-VVzPo73LwGC1i68rR2Gb4CAU76"
    try:
        response = requests.get(url_crypto, timeout=5)
        response.raise_for_status()
        crypto_data = response.json()
        print("\nCoinGecko API response (Bitcoin Price USD):")
        print(
            tabulate(
                crypto_data["bitcoin"].items(),
                headers=["Currency", "Price"],
                tablefmt="grid",
            )
        )
    except requests.exceptions.RequestException as e:
        print("Error fetching CoinGecko API:", e)

    # -------- COVID API --------
    url_covid = "https://disease.sh/v3/covid-19/all"
    try:
        response = requests.get(url_covid, timeout=5)
        response.raise_for_status()
        covid_data = response.json()
        print("\nCOVID-19 Global Statistics:")
        print(f"Total Cases  : {covid_data['cases']:,}")
        print(f"Total Deaths : {covid_data['deaths']:,}")
    except requests.exceptions.RequestException as e:
        print("Error fetching COVID-19 API:", e)


def api_from_command_line():
    print("\n--- API from Command Line Example ---")
    try:
        post_id = int(input("Enter a post ID (1-100): "))
        url = f"https://jsonplaceholder.typicode.com/posts/{post_id}"
        response = requests.get(url, timeout=5)
        response.raise_for_status()
        post = response.json()

        print("\nPost Details:")
        print(tabulate(post.items(), headers=["Field", "Value"], tablefmt="grid"))
    except ValueError:
        print("Invalid input. Please enter a number.")
    except requests.exceptions.RequestException as e:
        print("Error fetching post:", e)


def api_limits_example():
    print("\n--- API Limits Example ---")
    max_requests_per_minute = 5
    current_requests = 3
    print(f"Max requests allowed per minute: {max_requests_per_minute}")
    if current_requests < max_requests_per_minute:
        print("You can make more requests.")
    else:
        print("Request limit reached. Please wait.")


def api_for_js_spa():
    print("\n--- API in JavaScript SPA ---")
    example_js_code = """
fetch('https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=usd')
  .then(response => response.json())
  .then(data => console.log('Bitcoin Price USD:', data.bitcoin.usd))
  .catch(error => console.error(error));
"""
    print("Example JS code:\n", example_js_code)


def api_on_action_js_spa():
    print("\n--- API on Action: JavaScript SPA Demo ---")

    html_content = """
<!DOCTYPE html>
<html>
<head>
    <title>SPA API Demo</title>
</head>
<body>
    <h2>Bitcoin Price in USD (via API)</h2>
    <div id="price">Loading...</div>

    <script>
        fetch('https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=usd')
        .then(response => response.json())
        .then(data => {
            document.getElementById('price').innerText =
                'Bitcoin Price USD: ' + data.bitcoin.usd;
        })
        .catch(error => {
            document.getElementById('price').innerText = 'Error fetching data';
            console.error(error);
        });
    </script>
</body>
</html>
"""
    file_name = "spa_api_demo.html"
    with open(file_name, "w", encoding="utf-8") as f:
        f.write(html_content)

    print(f"SPA demo HTML file created: {file_name}")
    print("Open this file in a browser to see live API data.")


if __name__ == "__main__":
    print("\n---- ENHANCED REAL-TIME API INTEGRATION IN PYTHON DEMO ----")
    define_api_interface()
    remote_api_example()
    api_from_command_line()
    api_limits_example()
    api_for_js_spa()
    api_on_action_js_spa()
    print("\n---- DEMO COMPLETED ----")