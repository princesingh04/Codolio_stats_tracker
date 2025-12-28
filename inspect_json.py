import json

def find_keys(node, key_search, path=""):
    if isinstance(node, dict):
        for k, v in node.items():
            new_path = f"{path}.{k}"
            if key_search.lower() in k.lower():
                print(f"FOUND KEY: {new_path}")
                if isinstance(v, dict):
                    print(f"  Type: dict, Keys: {list(v.keys())[:5]}...")
                elif isinstance(v, list):
                    print(f"  Type: list, Len: {len(v)}")
            find_keys(v, key_search, new_path)
    elif isinstance(node, list):
        for i, item in enumerate(node):
            find_keys(item, key_search, f"{path}[{i}]")

try:
    with open('profile_full.json', encoding='utf-16') as f:
        data = json.load(f)
        print("--- Searching for 'daily' ---")
        find_keys(data, "daily")
except Exception as e:
    print(f"Error: {e}")
