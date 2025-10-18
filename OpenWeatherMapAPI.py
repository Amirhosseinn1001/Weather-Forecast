import requests

def printJSON(data,ident = 0) :
    spacing = ident * " "
    if(isinstance(data,dict)) :
        for key,value in data.items() :
            if(isinstance(value,(dict,list))) :
                print(f"{spacing}{key}:")
                printJSON(value,ident + 4)
            else :
                print(f"{spacing}{key}:{value}")
    elif(isinstance(data,list)) :
        for index,item in enumerate(data) :
            print(f"{spacing}[{index}] ")
            printJSON(item,ident + 4)
    else :
        print(f"{spacing}{data}")
        

coordinateParam = {
    "q" : "none",
    "appid" : "4ec3b336bb3c0993f1bd9a9ab2613bb4",
    "limit" : "1"
}

while(True) :
    cityName = input("Enter the city name... ")
    coordinateParam["q"] = cityName

    coordinateResponse = requests.get(url = "http://api.openweathermap.org/geo/1.0/direct",params = coordinateParam)
    data = coordinateResponse.json()

    if not data : 
        print("There is no city with the given name! ")
    else :
        break

latitude = data[0]["lat"]
longitude = data[0]["lon"]


weatherParam = {
    "lat" : str(latitude),
    "lon" : str(longitude),
    "appid" : "4ec3b336bb3c0993f1bd9a9ab2613bb4"
}
weatherResponse = requests.get(url = "https://api.openweathermap.org/data/2.5/weather?",params = weatherParam)
weatherList = weatherResponse.json()


printJSON(weatherList)