import asyncio
import aiohttp
import time


# --------------------------------------------------
# FUNCIÓN GENERAL PARA HACER PETICIONES
# --------------------------------------------------
async def pedir_json(session, url, nombre_api, headers=None):
    try:
        timeout = aiohttp.ClientTimeout(total=5)

        async with session.get(url, headers=headers, timeout=timeout) as response:
            response.raise_for_status()
            data = await response.json()
            return {"ok": True, "api": nombre_api, "data": data}

    except asyncio.TimeoutError:
        return {"ok": False, "api": nombre_api, "error": "Timeout: tardó demasiado"}
    except aiohttp.ClientError as e:
        return {"ok": False, "api": nombre_api, "error": f"Error de conexión: {e}"}
    except Exception as e:
        return {"ok": False, "api": nombre_api, "error": f"Error inesperado: {e}"}


# --------------------------------------------------
# FUNCIONES DE CADA API
# --------------------------------------------------
async def obtener_chuck(session):
    url = "https://api.chucknorris.io/jokes/random"
    resultado = await pedir_json(session, url, "Chuck Norris")

    if resultado["ok"]:
        chiste = resultado["data"].get("value", "No se encontró chiste")
        return f"Chuck Norris:\n   {chiste}"
    else:
        return f"Chuck Norris:\n   ERROR -> {resultado['error']}"


async def obtener_perro(session):
    url = "https://dog.ceo/api/breeds/image/random"
    resultado = await pedir_json(session, url, "Dog API")

    if resultado["ok"]:
        imagen = resultado["data"].get("message", "No se encontró imagen")
        return f"Foto de perro:\n   {imagen}"
    else:
        return f"Foto de perro:\n   ERROR -> {resultado['error']}"


async def obtener_gato(session):
    url = "https://catfact.ninja/fact"
    resultado = await pedir_json(session, url, "Cat Fact")

    if resultado["ok"]:
        dato = resultado["data"].get("fact", "No se encontró dato")
        return f"Dato sobre gatos:\n   {dato}"
    else:
        return f"Dato sobre gatos:\n   ERROR -> {resultado['error']}"


async def obtener_dad_joke(session):
    url = "https://icanhazdadjoke.com/"
    headers = {"Accept": "application/json"}
    resultado = await pedir_json(session, url, "Dad Joke", headers=headers)

    if resultado["ok"]:
        chiste = resultado["data"].get("joke", "No se encontró chiste")
        return f"Dad Joke:\n   {chiste}"
    else:
        return f"Dad Joke:\n   ERROR -> {resultado['error']}"


async def obtener_edad(session, nombre):
    url = f"https://api.agify.io?name={nombre}"
    resultado = await pedir_json(session, url, "Agify")

    if resultado["ok"]:
        edad = resultado["data"].get("age", "desconocida")
        nombre_api = resultado["data"].get("name", nombre)
        return f"Predicción de edad:\n   {nombre_api} podría tener {edad} años"
    else:
        return f"Predicción de edad:\n   ERROR -> {resultado['error']}"


async def obtener_chiste_corto(session):
    url = "https://official-joke-api.appspot.com/random_joke"
    resultado = await pedir_json(session, url, "Official Joke API")

    if resultado["ok"]:
        setup = resultado["data"].get("setup", "Sin inicio")
        punchline = resultado["data"].get("punchline", "Sin final")
        return f"Chiste corto:\n   {setup}\n   {punchline}"
    else:
        return f"Chiste corto:\n   ERROR -> {resultado['error']}"


# --------------------------------------------------
# FUNCIÓN PRINCIPAL
# --------------------------------------------------
async def main():
    print("\n" + "=" * 60)
    print("        PANEL DE APIs ASÍNCRONAS")
    print("=" * 60)
    print("Consultando varias APIs al mismo tiempo...\n")

    inicio = time.perf_counter()

    async with aiohttp.ClientSession() as session:
        tareas = [
            obtener_chuck(session),
            obtener_perro(session),
            obtener_gato(session),
            obtener_dad_joke(session),
            obtener_edad(session, "fausto"),
            obtener_chiste_corto(session)
        ]

        resultados = await asyncio.gather(*tareas, return_exceptions=True)

    fin = time.perf_counter()

    print("\n" + "-" * 60)
    print("CHISTES")
    print("-" * 60)
    print(resultados[0])
    print()
    print(resultados[3])
    print()
    print(resultados[5])

    print("\n" + "-" * 60)
    print("ANIMALES")
    print("-" * 60)
    print(resultados[1])
    print()
    print(resultados[2])

    print("\n" + "-" * 60)
    print("CURIOSIDAD")
    print("-" * 60)
    print(resultados[4])

    print("\n" + "=" * 60)
    print(f"Tiempo total de ejecución: {fin - inicio:.2f} segundos")
    print("=" * 60)


# --------------------------------------------------
# EJECUCIÓN DEL PROGRAMA
# --------------------------------------------------
if __name__ == "__main__":
    asyncio.run(main())