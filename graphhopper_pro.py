import requests
import urllib.parse
from colorama import init, Fore, Back, Style

init(autoreset=True)

route_url = "https://graphhopper.com/api/1/route?"
key = "a0b44ffd-c7c2-4657-9115-50e1bbf10a7c"  # ¡Reemplaza con tu clave de API!

def geocoding(location, key):
    while location == "":
        location = input(Fore.WHITE + "Enter the location again: ")

    geocode_url = "https://graphhopper.com/api/1/geocode?"
    url = geocode_url + urllib.parse.urlencode({"q": location, "limit": "1", "key": key})

    replydata = requests.get(url)
    json_status = replydata.status_code
    json_data = replydata.json()

    if json_status == 200 and len(json_data["hits"]) != 0:
        lat = json_data["hits"][0]["point"]["lat"]
        lng = json_data["hits"][0]["point"]["lng"]

        name = json_data["hits"][0]["name"]
        value = json_data["hits"][0]["osm_value"]

        if "country" in json_data["hits"][0]:
            country = json_data["hits"][0]["country"]
        else:
            country = ""

        if "state" in json_data["hits"][0]:
            state = json_data["hits"][0]["state"]
        else:
            state = ""

        if len(state) != 0 and len(country) != 0:
            new_loc = name + ", " + state + ", " + country
        elif len(state) != 0:
            new_loc = name + ", " + country
        else:
            new_loc = name

        print(Fore.YELLOW + "🌐 Geocoding API URL for " + new_loc + " (Location Type: " + value + "):")
        print(Fore.CYAN + url + Style.RESET_ALL)
        return json_status, lat, lng, new_loc
    else:
        lat = "null"
        lng = "null"
        new_loc = location
        if json_status != 200:
            print(Fore.RED + Style.BRIGHT + "❌ Geocode API status: " + str(json_status) + "\nError message: " + json_data["message"] + Style.RESET_ALL)
        return json_status, lat, lng, new_loc

# Preguntar por sistema de unidades (solo una vez al inicio)
print(Fore.YELLOW + Style.BRIGHT + "\n" + "="*60)
print(Fore.GREEN + Style.BRIGHT + "🛣️  GRAPHHOPPER PRO - SISTEMA DE NAVEGACIÓN")
print(Fore.YELLOW + Style.BRIGHT + "="*60 + Style.RESET_ALL)

print(Fore.YELLOW + "\n📏 SELECCIONE SISTEMA DE UNIDADES:")
print(Fore.YELLOW + "-" * 40)
print(Fore.CYAN + "1. Métrico (Kilómetros)")
print(Fore.CYAN + "2. Imperial (Millas)")
print(Fore.YELLOW + "-" * 40)
unit_choice = input(Fore.WHITE + "👉 Ingrese 1 o 2: ")
if unit_choice == "1":
    unit_system = "metric"
    print(Fore.GREEN + "✅ Usando sistema MÉTRICO.")
elif unit_choice == "2":
    unit_system = "imperial"
    print(Fore.GREEN + "✅ Usando sistema IMPERIAL.")
else:
    print(Fore.RED + "⚠️ Opción no válida. Usando sistema MÉTRICO por defecto.")
    unit_system = "metric"
print(Fore.BLUE + "="*60 + "\n")

while True:
    print(Fore.YELLOW + Style.BRIGHT + "\n" + "🚗 PERFILES DE VEHÍCULO DISPONIBLES:")
    print(Fore.YELLOW + "="*60)
    print(Fore.CYAN + "   🚗 car - Automóvil")
    print(Fore.CYAN + "   🚲 bike - Bicicleta")
    print(Fore.CYAN + "   🚶 foot - Caminando")
    print(Fore.YELLOW + "="*60)

    profile = ["car", "bike", "foot"]
    vehicle = input(Fore.WHITE + "👉 Enter a vehicle profile from the list above: ")

    if vehicle == "quit" or vehicle == "q":
        print(Fore.YELLOW + "👋 Saliendo del programa...")
        break
    elif vehicle in profile:
        vehicle = vehicle
        print(Fore.GREEN + f"✅ Perfil seleccionado: {vehicle}")
    else:
        vehicle = "car"
        print(Fore.RED + "⚠️ No valid vehicle profile was entered. Using the car profile.")

    loc1 = input(Fore.WHITE + "\n📍 Starting Location: ")
    if loc1 == "quit" or loc1 == "q":
        print(Fore.YELLOW + "👋 Saliendo del programa...")
        break
    orig = geocoding(loc1, key)

    loc2 = input(Fore.WHITE + "📍 Destination: ")
    if loc2 == "quit" or loc2 == "q":
        print(Fore.YELLOW + "👋 Saliendo del programa...")
        break
    dest = geocoding(loc2, key)

    print(Fore.BLUE + Style.BRIGHT + "\n" + "="*60)

    if orig[0] == 200 and dest[0] == 200:
        op = "&point=" + str(orig[1]) + "%2C" + str(orig[2])
        dp = "&point=" + str(dest[1]) + "%2C" + str(dest[2])

        paths_url = route_url + urllib.parse.urlencode({"key": key, "vehicle": vehicle}) + op + dp
        paths_status = requests.get(paths_url).status_code
        paths_data = requests.get(paths_url).json()

        print(Fore.GREEN + "✅ Routing API Status: " + str(paths_status))
        print(Fore.YELLOW + "🔗 Routing API URL:")
        print(Fore.CYAN + paths_url)
        print(Fore.BLUE + "="*60)
        
        print(Fore.GREEN + Style.BRIGHT + "\n📍 DIRECCIONES")
        print(Fore.CYAN + f"   Desde: {orig[3]}")
        print(Fore.CYAN + f"   Hasta: {dest[3]}")
        print(Fore.CYAN + f"   Modo: {vehicle}")
        print(Fore.BLUE + "="*60)

        if paths_status == 200:
            # Convertir distancia
            miles = (paths_data["paths"][0]["distance"]) / 1000 / 1.61
            km = (paths_data["paths"][0]["distance"]) / 1000

            # Convertir tiempo
            sec = int(paths_data["paths"][0]["time"] / 1000 % 60)
            min = int(paths_data["paths"][0]["time"] / 1000 / 60 % 60)
            hr = int(paths_data["paths"][0]["time"] / 1000 / 60 / 60)

            # Mostrar distancia según unidad seleccionada
            if unit_system == "metric":
                distancia_str = f"{km:.1f} km"
            else:
                distancia_str = f"{miles:.1f} millas"
            
            print(Fore.CYAN + Style.BRIGHT + f"📏 Distancia recorrida: {distancia_str}" + Style.RESET_ALL)
            print(Fore.MAGENTA + Style.BRIGHT + f"⏱️  Duración del viaje: {hr:02d}:{min:02d}:{sec:02d}" + Style.RESET_ALL)
            print(Fore.BLUE + "-"*60)

            # Mostrar instrucciones paso a paso
            print(Fore.YELLOW + Style.BRIGHT + "📋 INSTRUCCIONES PASO A PASO:")
            for each in range(len(paths_data["paths"][0]["instructions"])):
                path = paths_data["paths"][0]["instructions"][each]["text"]
                distance = paths_data["paths"][0]["instructions"][each]["distance"]
                
                if unit_system == "metric":
                    distancia_paso = f"{distance/1000:.1f} km"
                else:
                    distancia_paso = f"{distance/1000/1.61:.1f} millas"
                
                print(Style.BRIGHT + f"   {path} ({distancia_paso})" + Style.RESET_ALL)
            
            print(Fore.BLUE + "="*60)
            print(Fore.GREEN + Style.BRIGHT + "✅ Viaje completado exitosamente!" + Style.RESET_ALL)
            print(Fore.BLUE + "="*60)
        else:
            if "message" in paths_data:
                print(Fore.RED + Style.BRIGHT + "❌ Error message: " + paths_data["message"] + Style.RESET_ALL)
            else:
                print(Fore.RED + Style.BRIGHT + "❌ An error occurred with the routing API." + Style.RESET_ALL)
            print(Fore.RED + "="*60)
