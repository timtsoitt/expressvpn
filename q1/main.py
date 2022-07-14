from ast import While
import os
import json
import requests
import datetime
import sys

# Some constants
COST = 133.7
DATE = 90
SINCE = (datetime.datetime.now() - datetime.timedelta(DATE)).strftime(
    "%Y-%m-%dT%H:%M:%S"
)

# Verify you have set Github token as an environment variable
try:
    TOKEN = os.environ["GH_TOKEN"]
except KeyError:
    print("Set your Github token using this command, export GH_TOKEN=<TOKEN>")
    sys.exit(1)

# A counter to be used to handle API calling.
page_counter = 1

# To store the email of "Active Committer"
committers = set()

while True:
    # Fetch a list of commits from the repository.
    response = requests.get(
        "https://api.github.com/repos/torvalds/linux/commits",
        headers={
            "Accept": "application/vnd.github+json",
            "Authorization": f"token {TOKEN}",
        },
        params={
            "page": page_counter,
            "per_page": 100,
            "since": SINCE,
        },
    )

    # If the API cannot be called successfully (status code 200), exit the program.
    assert (
        response.status_code == 200
    ), f"Error. Status code is {response.status_code}. Your token maybe invalid."

    json_ = response.json()

    # If there is not commit can be found, exit the loop.
    if len(json_) == 0:
        break

    # Increment to fetch the next page.
    page_counter += 1

    # Store the email of "Active Committer".
    for item in json_:
        author = item["commit"]["author"]["email"]
        committer = item["commit"]["committer"]["email"]

        committers.add(author)
        committers.add(committer)

# Print out the result.
print(f"Number of active committers is {len(committers)}.")
print(f"The cost is ${COST * len(committers)}.")
