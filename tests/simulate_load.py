import argparse
import random
import threading
import time
import requests

parser = argparse.ArgumentParser()
parser.add_argument("--target", required=True)
parser.add_argument("--rate", type=int, default=50)
parser.add_argument("--inject-errors", action="store_true")
args = parser.parse_args()

stop = threading.Event()
stats = {"success": 0, "errors": 0}

def worker():
    while not stop.is_set():
        try:
            url = args.target
            if args.inject_errors and random.random() < 0.30:
                url = args.target.rstrip("/") + "/invalid-lab9-route"

            response = requests.get(url, timeout=5)
            if response.status_code >= 400:
                stats["errors"] += 1
            else:
                stats["success"] += 1
        except requests.RequestException:
            stats["errors"] += 1

def main():
    threads = []
    interval = 1 / max(args.rate, 1)

    print(f"Load test started: {args.rate} requests/sec")
    print("Inject errors:", args.inject_errors)
    print("Press CTRL+C to stop")

    try:
        while True:
            start = time.time()
            for _ in range(args.rate):
                t = threading.Thread(target=worker_request)
                t.start()
                threads.append(t)
            elapsed = time.time() - start
            print(f"Success: {stats['success']} | Errors: {stats['errors']}")
            time.sleep(max(0, 1 - elapsed))
    except KeyboardInterrupt:
        print("\nLoad test stopped.")

def worker_request():
    try:
        url = args.target
        if args.inject_errors and random.random() < 0.30:
            url = args.target.rstrip("/") + "/invalid-lab9-route"
        response = requests.get(url, timeout=5)
        if response.status_code >= 400:
            stats["errors"] += 1
        else:
            stats["success"] += 1
    except requests.RequestException:
        stats["errors"] += 1

if __name__ == "__main__":
    main()
