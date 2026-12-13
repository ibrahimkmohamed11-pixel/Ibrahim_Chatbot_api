import requests
from urllib.parse import quote

print("hello my name is Ibrahim, Merry Christmas!!!")

print("Ask AI anything. \n")

while True:
    question = input("You: ")

    if question.lower() == "quit":
        break

    response = requests.get("https://text.pollinations.ai/" + quote(question))

    print("Ai:", response.text)
    print()