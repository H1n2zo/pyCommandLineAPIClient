import argparse
import json
import sys
import requests

BASE_URL = "http://127.0.0.1:8000"

def display(response):
    """Print the API response nicely, or show an error."""
    if response.ok:
        print(json.dumps(response.json(), indent=2))
    else:
        error = response.json().get("detail", "Unknown error")
        print(f"ERROR {response.status_code}: {error}", file=sys.stderr)
        sys.exit(1)


def do_list(args):
    response = requests.get(f"{BASE_URL}/users")
    display(response)


def do_get(args):
    response = requests.get(f"{BASE_URL}/users/{args.id}")
    display(response)


def do_create(args):
    data = {"name": args.name, "email": args.email}
    if args.age:
        data["age"] = args.age
    response = requests.post(f"{BASE_URL}/users", json=data)
    display(response)


def do_update(args):
    data = {}
    if args.name:  data["name"]  = args.name
    if args.email: data["email"] = args.email
    if args.age:   data["age"]   = args.age
    response = requests.patch(f"{BASE_URL}/users/{args.id}", json=data)
    display(response)


def do_delete(args):
    response = requests.delete(f"{BASE_URL}/users/{args.id}")
    display(response)

def main():
    parser = argparse.ArgumentParser(description="User API Client")
    subparsers = parser.add_subparsers(dest="command", required=True)
    subparsers.add_parser("list", help="List all users")
    p = subparsers.add_parser("get", help="Get user by ID")
    p.add_argument("id", type=int, help="User ID number")
    p = subparsers.add_parser("create", help="Create a new user")
    p.add_argument("--name",  required=True, help="Full name")
    p.add_argument("--email", required=True, help="Email address")
    p.add_argument("--age",   type=int,      help="Age (optional)")
    p = subparsers.add_parser("update", help="Update a user")
    p.add_argument("id",      type=int)
    p.add_argument("--name")
    p.add_argument("--email")
    p.add_argument("--age",   type=int)
    p = subparsers.add_parser("delete", help="Delete a user")
    p.add_argument("id", type=int)

    args = parser.parse_args()

    commands = {
        "list":   do_list,
        "get":    do_get,
        "create": do_create,
        "update": do_update,
        "delete": do_delete,
    }
    commands[args.command](args)


if __name__ == "__main__":
    main() 