from urllib.request import urlopen


def main() -> None:
    with urlopen("http://127.0.0.1:8000/properties", timeout=10) as response:
        print(response.read().decode())

if __name__ == "__main__":
    main()
