import json, os, urllib.request
from datetime import datetime, timezone

API = ("https://store-site-backend-static.ak.epicgames.com/freeGamesPromotions"
       "?locale=es-ES&country=CL&allowCountries=CL")
ESTADO = "avisados.json"  # recuerda lo ya avisado para no repetir


def pedir(url, data=None):
    req = urllib.request.Request(url, data=data, headers={
        "User-Agent": "aviso-epic/1.0", "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read()


def fecha(s):
    return datetime.fromisoformat(s.replace("Z", "+00:00"))


def gratis_ahora(juegos, ahora):
    for j in juegos:
        for grupo in (j.get("promotions") or {}).get("promotionalOffers") or []:
            for o in grupo["promotionalOffers"]:
                activa = fecha(o["startDate"]) <= ahora < fecha(o["endDate"])
                # discountPercentage 0 = se paga 0% del precio
                if activa and o["discountSetting"]["discountPercentage"] == 0:
                    yield j, fecha(o["endDate"])


def link(j):
    mapeos = (j.get("catalogNs") or {}).get("mappings") or j.get("offerMappings") or []
    slug = mapeos[0]["pageSlug"] if mapeos else j.get("productSlug")
    if not slug:
        return "https://store.epicgames.com/es-ES/free-games"
    return f"https://store.epicgames.com/es-ES/p/{slug.removesuffix('/home')}"


def main():
    webhook = os.environ["DISCORD_WEBHOOK"]
    usuario = os.environ.get("DISCORD_USER_ID", "")
    juegos = json.loads(pedir(API))["data"]["Catalog"]["searchStore"]["elements"]
    try:
        with open(ESTADO) as f:
            avisados = json.load(f)
    except FileNotFoundError:
        avisados = []

    for j, fin in gratis_ahora(juegos, datetime.now(timezone.utc)):
        clave = f"{j['id']}|{fin.isoformat()}"
        if clave in avisados:
            continue
        mencion = f"<@{usuario}> " if usuario else ""
        texto = (f"{mencion}🎮 **{j['title']}** está gratis en Epic.\n"
                 f"Reclámalo antes del <t:{int(fin.timestamp())}:f>\n{link(j)}")
        pedir(webhook, json.dumps({"content": texto}).encode())
        avisados.append(clave)
        with open(ESTADO, "w") as f:
            json.dump(avisados[-100:], f)
        print("Avisado:", j["title"])


if __name__ == "__main__":
    main()
