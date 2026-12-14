import argparse
import json
import time
from pathlib import Path
import requests


def load_platforms(config_path: Path) -> dict:
    with config_path.open("r", encoding="utf-8") as file:
        return json.load(file)


def check_username(username: str, platforms: dict, timeout: int, delay: float) -> list:
    results = []

    for name, url_template in platforms.items():
        url = url_template.format(username)
        try:
            response = requests.get(url, timeout=timeout)
            if response.status_code == 200:
                status = "found"
                print(f"Found on {name}: {url}")
            elif response.status_code == 404:
                status = "not_found"
                print(f"Not found on {name}")
            else:
                status = "unexpected"
                print(f"Unexpected status on {name}: {response.status_code}")

            results.append(
                {
                    "platform": name,
                    "username": username,
                    "status": status,
                    "http_code": response.status_code,
                    "url": url,
                }
            )
        except requests.RequestException as error:
            print(f"Request error on {name}: {error}")
            results.append(
                {
                    "platform": name,
                    "username": username,
                    "status": "error",
                    "http_code": None,
                    "url": url,
                    "error": str(error),
                }
            )

        time.sleep(delay)

    return results


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Check username availability across configured platforms."
    )
    parser.add_argument("username", help="Username to check")
    parser.add_argument(
        "-c",
        "--config",
        default="platforms.json",
        help="Path to JSON file with platform URL templates",
    )
    parser.add_argument(
        "-t",
        "--timeout",
        type=int,
        default=5,
        help="Request timeout in seconds",
    )
    parser.add_argument(
        "-d",
        "--delay",
        type=float,
        default=1.0,
        help="Delay between requests in seconds",
    )
    parser.add_argument(
        "-o",
        "--output",
        help="Optional output JSON file path",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    platforms = load_platforms(Path(args.config))
    results = check_username(
        args.username.strip(),
        platforms,
        args.timeout,
        args.delay,
    )

    if args.output:
        output_path = Path(args.output)
        with output_path.open("w", encoding="utf-8") as file:
            json.dump(results, file, indent=2)
        print(f"Saved results to {output_path}")


if __name__ == "__main__":
    main()