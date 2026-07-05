import requests
import urllib.parse

route_url = "https://graphhopper.com/api/1/route?"
key = "54c66894-0df5-491f-b321-2479eedb9890"  

def geocoding(location, key):
    geocode_url = "https://graphhopper.com/api/1/geocode?"

    url = geocode_url + urllib.parse.urlencode({"q": location, "limit": "1", "key": key, "locale": "es"})

    replydata = requests.get(url)
    json_status = replydata.status_code
   
    if json_status == 200:
        json_data = replydata.json()
        if len(json_data["hits"]) == 0:
            return 404, "null", "null", location
            
        lat = json_data["hits"][0]["point"]["lat"]
        lng = json_data["hits"][0]["point"]["lng"]
        name = json_data["hits"][0]["name"]
        
        country = json_data["hits"][0].get("country", "")
        state = json_data["hits"][0].get("state", "")
       
        if len(state) != 0 and len(country) != 0:
            new_loc = name + ", " + state + ", " + country
        elif len(country) != 0:
            new_loc = name + ", " + country
        else:
            new_loc = name
    else:
        lat = "null"
        lng = "null"
        new_loc = location
        
    return json_status, lat, lng, new_loc


while True:
    print("\n=======================================================")
    print(" Sistema de Rutas Chile - Argentina (GraphHopper) ")
    print("=======================================================")
    print("(* Ingrese la letra 's' o 'q' para salir en cualquier campo)")
    print("=======================================================")

   
    loc1 = input("Ciudad de Origen (Ej: Santiago, Chile): ").strip()
    if loc1.lower() in ["s", "q", "quit"]:
        break
    
   
    orig = geocoding(loc1, key)
    if orig[0] != 200 or orig[1] == "null":
        print(f"No se pudo encontrar la ubicación: {loc1}. Intente de nuevo.")
        continue
    print(f"-> Origen confirmado: {orig[3]}")

    
    loc2 = input("Ciudad de Destino (Ej: Mendoza, Argentina): ").strip()
    if loc2.lower() in ["s", "q", "quit"]:
        break

    if not loc1 or not loc2:
        print("Las ciudades no pueden estar vacías. Intente nuevamente.")
        continue

    dest = geocoding(loc2, key)
    if dest[0] != 200 or dest[1] == "null":
        print(f"No se pudo encontrar la ubicación: {loc2}. Intente de nuevo.")
        continue
    print(f"-> Destino confirmado: {dest[3]}")

    
    print("\n+++++++++++++++++++++++++++++++++++++++++++++")
    print(" Medios de transporte disponibles:")
    print("+++++++++++++++++++++++++++++++++++++++++++++")
    print(" Opción 1: Automóvil")
    print(" Opción 2: Bicicleta")
    print(" Opción 3: Caminando / A pie")
    print("+++++++++++++++++++++++++++++++++++++++++++++")
    
    entrada_transporte = input("Escriba el medio de transporte (Automóvil, Bicicleta, Caminando / A pie) o 's' para salir: ").strip().lower()
    if entrada_transporte in ["s", "q", "quit"]:
        break
    
    
    if "auto" in entrada_transporte or "móvil" in entrada_transporte or "movil" in entrada_transporte or "1" in entrada_transporte:
        perfil_transporte = "car"
        nombre_transporte = "Automóvil"
    elif "bici" in entrada_transporte or "2" in entrada_transporte:
        perfil_transporte = "bike"
        nombre_transporte = "Bicicleta"
    elif "camin" in entrada_transporte or "pie" in entrada_transporte or "3" in entrada_transporte:
        perfil_transporte = "foot"
        nombre_transporte = "Caminando / A pie"
    else:
        perfil_transporte = "car"
        nombre_transporte = "Automóvil"
        print("Perfil no reconocido o vacío. Se utilizará 'Automóvil' por defecto.")

    
    print("=================================================")
    if orig[0] == 200 and dest[0] == 200:
        op = "&point=" + str(orig[1]) + "%2C" + str(orig[2])
        dp = "&point=" + str(dest[1]) + "%2C" + str(dest[2])
        
       
        paths_url = route_url + urllib.parse.urlencode({"key": key, "vehicle": perfil_transporte, "locale": "es"}) + op + dp
        
        respuesta_ruta = requests.get(paths_url)
        paths_status = respuesta_ruta.status_code
        paths_data = respuesta_ruta.json()
        
        print("Estado de la API de Rutas: " + str(paths_status))
        print("URL de la API de Rutas:\n" + paths_url)
        print("=================================================")
        print(" Indicaciones desde " + orig[3] + " hasta " + dest[3] + " en: " + nombre_transporte)
        print("=================================================")
        
        if paths_status == 200:
           
            km = (paths_data["paths"][0]["distance"]) / 1000
            miles = km * 0.621371
            
            sec = int(paths_data["paths"][0]["time"] / 1000 % 60)
            min_ = int(paths_data["paths"][0]["time"] / 1000 / 60 % 60)
            hr = int(paths_data["paths"][0]["time"] / 1000 / 60 / 60)
            
            print(" Distancia Recorrida: {0:.1f} km / {1:.1f} millas".format(km, miles))
            print(" Duración del Viaje : {0:02d} horas, {1:02d} minutos y {2:02d} segundos".format(hr, min_, sec))
            print("=================================================")
            
           
            print(" NARRATIVA DEL VIAJE (PASO A PASO):")
            print("-------------------------------------------------")
            for i in range(len(paths_data["paths"][0]["instructions"])):
                path = paths_data["paths"][0]["instructions"][i]["text"]
                distance = paths_data["paths"][0]["instructions"][i]["distance"]
                print("{0}. {1} ({2:.1f} km / {3:.1f} millas)".format(i + 1, path, distance / 1000, (distance / 1000) * 0.621371))
            print("=================================================")
        else:
            print("Error al calcular la ruta: " + paths_data.get("message", "Verifique las conexiones terrestres."))
            print("*************************************************")

print("\nGracias por utilizar el sistema. ¡Programa finalizado con éxito!")