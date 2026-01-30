urls = [
    "https://api.github.com/users/octocat",
    "https://jsonplaceholder.typicode.com/posts",
    "https://reqres.in/api/users",
    "https://api.open-meteo.com/v1/forecast?latitude=23.8&longitude=90.4&current_weather=true",
    "https://restcountries.com/v3.1/all",
    "https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd",
    "https://api.publicapis.org/entries",
    "https://catfact.ninja/fact",
    "https://ipinfo.io/json",
    "https://openlibrary.org/search.json?q=python"
]

# Extract domains from each URL
for url in urls:
    domain = url.split("//")[1].split("/")[0]
    print(domain)
