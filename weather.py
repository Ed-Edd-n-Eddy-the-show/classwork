respones = [("Wear jeans and a T-shirt",
             "Wear jeans and a T-shirt \nI recommend a jumper as well",
             "Wear jeans and a T-shirt\nI recommend a jumper as well \nTake a jacket with you",
             "Wear jeans and a T-shirt\nI recommend a jumper as well \nTake a jacket with you\nMake it a warm coat, actually\nI think gloves are in order"),
            ("Don't forget your umbrella")]
def WeartherForecast(respones):
    print("what is the weather forecast for tomorrow")
    temperature = int(input("Temperature: "))
    rain = input("Will it rain (yes/no): ")
    if temperature > 20:
        respones[0] 