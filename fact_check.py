import requests

API_KEY = "AIzaSyDevXhzJVsodlvafOTEM7gVfE5HeR8ZpwQ"

query = input("Enter claim: ")

url = f"https://factchecktools.googleapis.com/v1alpha1/claims:search?query={query}&key={API_KEY}"

response = requests.get(url)

data = response.json()

print("\nFACT CHECK RESULTS:\n")

if "claims" in data:

    for claim in data["claims"]:

        text = claim.get("text")

        print("Claim:", text)

        if "claimReview" in claim:

            review = claim["claimReview"][0]

            print("Rating:", review.get("textualRating"))

            print("Publisher:", review["publisher"]["name"])

            print()

else:
    print("No fact-check results found.")