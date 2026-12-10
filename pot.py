import os, sys, time, logging
import requests

API = "https://dashboard.honeygain.com/api/v1"
EMAIL, PASSWORD = os.environ["HG_EMAIL"], os.environ["HG_PASSWORD"]
CHECK_EVERY = int(os.getenv("CHECK_EVERY_MIN", "180")) * 60  # shortcut: polling, sem agendamento exato
logging.basicConfig(level=logging.INFO, format="%(asctime)s %(message)s", stream=sys.stdout)
log = logging.getLogger("pot")


def login():
    r = requests.post(f"{API}/users/tokens", json={"email": EMAIL, "password": PASSWORD}, timeout=30)
    r.raise_for_status()
    return r.json()["data"]["access_token"]


def claim(token):
    h = {"Authorization": f"Bearer {token}"}
    r = requests.post(f"{API}/contest_winnings", headers=h, timeout=30)
    return r.status_code, r.text[:200]


def main():
    while True:
        try:
            code, body = claim(login())
            if code in (200, 201):
                log.info("Pot aberto! %s", body)
                time.sleep(20 * 3600)  # já abriu hoje, só volta a tentar depois
                continue
            log.info("Ainda não liberado (%s): %s", code, body)
        except Exception as e:
            log.warning("Erro: %s", e)
        time.sleep(CHECK_EVERY)


if __name__ == "__main__":
    main()
