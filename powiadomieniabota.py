import requests
import time

BASE_URL = "https://ftrodzinie.pl/wp-admin/admin-ajax.php"

headers = {
    "User-Agent": "Mozilla/5.0",
    "X-Requested-With": "XMLHttpRequest",
    "Referer": "https://ftrodzinie.pl/zapisy-narzeczeni/"
}

# tylko osoby które Cię interesują
providers = {
    "Cela Wotas Kraków, Parafia Św. Jadwigi Królowej - Prądnik Biały": 79
    
}

# TELEGRAM
BOT_TOKEN = "8726921392:AAEFQsHan_JaTdsmZnIRV7NsGUZJuZnfknk"
CHAT_ID = "8657565464"


def send_telegram(msg):

    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"

    data = {
        "chat_id": CHAT_ID,
        "text": msg
    }

    requests.post(url, data=data)


def check_slots(provider_id):

    url = (
        f"{BASE_URL}"
        f"?action=wpamelia_api"
        f"&call=/slots"
        f"&serviceId=6"
        f"&serviceDuration=2700"
        f"&providerIds[]={provider_id}"
        f"&extras=[]"
        f"&group=1"
        f"&page=booking"
        f"&persons=1"
    )

    r = requests.get(url, headers=headers)

    if r.status_code != 200:
        print("Błąd:", r.status_code)
        return {}

    data = r.json()

    return data["data"]["slots"]


print("Start monitoringu terminów...")

while True:

    for name, pid in providers.items():

        slots = check_slots(pid)

        if not slots:
            print(name, "brak terminów")
            continue

        for date in slots:
            for time_slot in slots[date]:

                msg = f"WOLNY TERMIN!\n{name}\n{date} {time_slot}\nhttps://ftrodzinie.pl/zapisy-narzeczeni/"

                print(msg)

                send_telegram(msg)

    # sprawdzanie co 60 sekund
    time.sleep(600)