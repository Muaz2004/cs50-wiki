import os

def get_entry(title):
    try:
        with open(f"entries/{title}.md", "r") as file:
            return file.read()
    except FileNotFoundError:
        return None

def list_entries():
    entries = os.listdir("entries/")
    return [entry.replace(".md", "") for entry in entries if entry.endswith(".md")]
