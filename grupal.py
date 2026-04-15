import asyncio
import aiohttp
import time


# ---------- FUNCIONES PARA CADA API ----------

async def fetch_json(session, url, nombre_api):
    try:
        async with session.get(url, timeout=aiohttp.ClientTimeout(total=5)) as response:
            response.raise_for_status()
            data = await response.json()
            return {"api": nombre_api, "ok": True, "data": data}
    except asyncio.TimeoutError:
        return {"api": nombre_api, "ok": False, "error": "Timeout: la petición tardó demasiado"}
    except aiohttp.ClientError as e:
        return {"api": nombre_api, "ok": False, "error": f"Error de cliente: {e}"}
    except Exception as e:
        return {"api": nombre_api, "ok": False, "error": f"Error inesperado: {e}"}


async def chuck_norris(session):
    url = "https://api.chucknorris.io/jokes/random"
    resultado = await fetch_json(session, url, "Chuck Norris")
    if resultado["ok"]:
        chiste = resultado["data"].get("value", "No se encontró chiste")
        return f" Chuck Norris: {chiste}"
    return f" Chuck Norris: ERROR -> {resultado['error']}"


async def dog_api(session):
    url = "https://dog.ceo/api/breeds/image/random"
    resultado = await fetch_json(session, url, "Dog API")
    if resultado["ok"]:
        imagen = resultado["data"].get("message", "No se encontró imagen")
        return f" Perro: {imagen}"
    return f" Perro: ERROR -> {resultado['error']}"


async def cat_fact(session):
    url = "https://catfact.ninja/fact"
    resultado = await fetch_json(session, url, "Cat Fact")
    if resultado["ok"]:
        dato = resultado["data"].get("fact", "No se encontró dato")
        return f" Gato: {dato}"
    return f" Gato: ERROR -> {resultado['error']}"


async def chiste_es(session):
    url = "https://icanhazdadjoke.com/"
    headers = {"Accept": "application/json"}
    try:
        async with session.get(url, headers=headers, timeout=aiohttp.ClientTimeout(total=5)) as response:
            response.raise_for_status()
            data = await response.json()
            chiste = data.get("joke", "No se encontró chiste")
            return f" Dad joke: {chiste}"
    except asyncio.TimeoutError:
        return " Dad joke: ERROR -> Timeout"
    except aiohttp.ClientError as e:
        return f" Dad joke: ERROR -> {e}"
    except Exception as e:
        return f" Dad joke: ERROR -> {e}"


async def age_prediction(session, nombre):
    url = f"https://api.agify.io?name={nombre}"
    resultado = await fetch_json(session, url, "Agify")
    if resultado["ok"]:
        edad = resultado["data"].get("age", "desconocida")
        nombre_resp = resultado["data"].get("name", nombre)
        return f" Edad estimada para {nombre_resp}: {edad}"
    return f" Edad estimada: ERROR -> {resultado['error']}"


async def joke_official(session):
    url = "https://official-joke-api.appspot.com/random_joke"
    resultado = await fetch_json(session, url, "Official Joke API")
    if resultado["ok"]:
        setup = resultado["data"].get("setup", "")
        punchline = resultado["data"].get("punchline", "")
        return f" Chiste corto: {setup} - {punchline}"
    return f" Chiste corto: ERROR -> {resultado['error']}"


# ---------- FUNCIÓN PRINCIPAL ----------

async def main():
    inicio = time.perf_counter()

    async with aiohttp.ClientSession() as session:
        tareas = [
            chuck_norris(session),
            dog_api(session),
            cat_fact(session),
            chiste_es(session),
            age_prediction(session, "fausto"),
            joke_official(session),
        ]

        resultados = await asyncio.gather(*tareas, return_exceptions=True)

    fin = time.perf_counter()

    print("\n" + "=" * 60)
    print(" RESULTADOS DE LAS APIs ASÍNCRONAS ")
    print("=" * 60)

    for i, resultado in enumerate(resultados, start=1):
        if isinstance(resultado, Exception):
            print(f"{i}. ERROR inesperado -> {resultado}")
        else:
            print(f"{i}. {resultado}")

    print("=" * 60)
    print(f"Tiempo total: {fin - inicio:.2f} segundos")
    print("=" * 60)


if __name__ == "__main__":
    asyncio.run(main())