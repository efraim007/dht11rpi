import requests
import time
from pigpio_dht import DHT11

apikey = "123456789"

# Adatok kuldese a sajat php api-ra vagy Thingspeak felhőbe
def send_data_to_api(temperature, humidity):
    url = f'http://192.168.0.181/sensor/insert_data_apikey.php?api_key={apikey}&temperature={temperature}&humidity={humidity}'
    #url = f'https://api.thingspeak.com/update?api_key={apikey}&field1={temp}&field2={humidity}'
    print(f"Kuldesi URL: {url}")
    try:
        response = requests.get(url)
        print(f"Valasz kod: {response.status_code}")
        print(f"Valasz szoveg: {response.text}")
        
        if response.status_code == 200:
            print(f"Sikeres adatkuuldes: Homerseklet={temperature}, Paratartalom={humidity}")
        else:
            print(f"Sikertelen adatkuuldes: {response.status_code}")
    except Exception as e:
        print(f"Hiba a kuldes soran: {e}")

sensor = DHT11(4)  # GPIO4 (BCM szamozas)

# Vegtelen ciklus 10 masodperces idokozonken
while True:

    #temperature = round(random.uniform(15.0, 25.0), 2)  # Példa: 20-30°C között
    #humidity = round(random.uniform(1015.0, 1025.0), 2)     # Példa: 30-70% között
    
    #Szenzor olvasás
    result = sensor.read()
    if result['valid']:
        temperature = round(result['temp_c'], 2)
        humidity = round(result['humidity'], 2)
        print(f"{temperature:05.2f}*C {humidity:05.2f}%")
        
        # Adatok kuldese
        send_data_to_api(temperature, humidity)
    #szenzor olvasás vége
    else:
        print("Ervenytelen szenzor olvasas")
    
    # 10 masodperces varakozas
    time.sleep(10)