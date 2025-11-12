import requests
def get_random_joke():
    url="https://official-joke-api.appspot.com/random_joke"
    response=requests.get(url)
    if response.status_code==200:
        joke_data=response.json()
        print(f"Full json response {response.json()}")
        return f"{joke_data['setup']}- {joke_data['punchline']}"
    else:
        return "failed to retrive a joke"
print("Welcome to the random joke generator")
while True:
    user_input= input("please 'enter' to get a new joke or type 'q' to exit: ")
    if user_input in ('q','exit'):
        print("bye")
        break
    joke=get_random_joke()
    print(joke)