import sys
import requests

API_URL = "https://v2.jokeapi.dev/joke/Any?safe-mode"


def fetch_joke(url: str = API_URL) -> str:
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    data = response.json()

    if data.get("error"):
        raise RuntimeError(data.get("message", "Erreur renvoyée par l'API"))

    if data.get("type") == "single":
        return data["joke"]

    setup = data.get("setup", "")
    delivery = data.get("delivery", "")
    return f"{setup}\n{delivery}".strip()


def main() -> int:
    try:
        joke = fetch_joke()
        print(joke)
        return 0
    except requests.RequestException as exc:
        print(f"Erreur réseau / HTTP : {exc}", file=sys.stderr)
        return 1
    except Exception as exc:
        print(f"Erreur : {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())