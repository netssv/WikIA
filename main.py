import os
import json
import subprocess
import platform

DB_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "prompts_db.json")

# Seed data: Only used to initialize the database file (prompts_db.json) if it does not exist.
# During execution, all prompts are loaded directly from the JSON database.
PRELOADED_PROMPTS = [
    {
        "name": "ChatGPT - Python Refactoring",
        "url": "https://chatgpt.com",
        "example_prompt": "Refactor this Python function for better readability and performance. Keep it under 50 lines and use snake_case.",
        "description": "Prompts ChatGPT to optimize Python code structure and follow PEP 8 standards.",
        "votes": 12,
        "category": "coding"
    },
    {
        "name": "Google Gemini - Multimodal Explainer",
        "url": "https://gemini.google.com",
        "example_prompt": "Explain the architecture described in this diagram. Break down the components and data flow step by step.",
        "description": "Designed for Gemini to analyze and describe architecture diagrams or UI mockups.",
        "votes": 8,
        "category": "learning"
    },
    {
        "name": "Claude - Memory Leak Debugger",
        "url": "https://claude.ai",
        "example_prompt": "Analyze this Node.js/Python script to identify potential memory leaks or resource consumption issues.",
        "description": "Directs Claude to perform deep code diagnostics, focusing on memory and resource leaks.",
        "votes": 15,
        "category": "coding"
    }
]

def load_prompts() -> list:
    """Loads prompts from the JSON database or initializes them with defaults."""
    if not os.path.exists(DB_FILE):
        save_prompts(PRELOADED_PROMPTS)
        return PRELOADED_PROMPTS
    try:
        with open(DB_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)
            if isinstance(data, list) and len(data) > 0 and "name" in data[0]:
                return data
    except (json.JSONDecodeError, KeyError, IOError):
        pass
    save_prompts(PRELOADED_PROMPTS)
    return PRELOADED_PROMPTS

def save_prompts(prompts: list) -> None:
    """Saves the prompts list to the JSON database."""
    try:
        with open(DB_FILE, "w", encoding="utf-8") as file:
            json.dump(prompts, file, indent=4, ensure_ascii=False)
    except IOError as e:
        print(f"\n[Error] Could not save database: {e}")

def copy_to_clipboard(text: str) -> bool:
    """Copies text to the system clipboard using native tools without dependencies."""
    try:
        system = platform.system()
        if system == "Darwin":
            subprocess.run("pbcopy", input=text.encode("utf-8"), check=True)
            return True
        elif system == "Windows":
            subprocess.run("clip", input=text.encode("utf-8"), check=True, shell=True)
            return True
        elif system == "Linux":
            for tool in [["xclip", "-selection", "clipboard"], ["xsel", "--clipboard", "--input"]]:
                try:
                    subprocess.run(tool, input=text.encode("utf-8"), check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                    return True
                except FileNotFoundError:
                    continue
    except Exception:
        pass
    return False

def print_prompts_list(prompts: list) -> list:
    """Prints the list of prompts sorted by votes DESC and returns the sorted list."""
    sorted_prompts = sorted(prompts, key=lambda p: p.get("votes", 0), reverse=True)
    print("\n" + "=" * 60)
    print("\033[1m\033[95m             wikIA - PROMPT ENGINEERING LIBRARY\033[0m")
    print("=" * 60)
    for index, item in enumerate(sorted_prompts, start=1):
        print(f"\n{index}. \033[1m{item['name']}\033[0m | Category: \033[94m{item['category'].upper()}\033[0m")
        print(f"   Target:      \033[36m{item['url']}\033[0m")
        print(f"   Description: {item['description']}")
        print(f"   Prompt Text: \"\033[93m{item['example_prompt']}\033[0m\"")
        print(f"   Votes:       \033[92m{item['votes']}\033[0m")
    print("=" * 60)
    return sorted_prompts

def view_all_prompts(prompts: list) -> None:
    """Displays all prompts sorted by votes DESC and allows copying to clipboard."""
    sorted_prompts = print_prompts_list(prompts)
    choice = input("\nEnter number to copy prompt text (or Enter to go back): ").strip()
    if choice.isdigit() and 0 <= (idx := int(choice) - 1) < len(sorted_prompts):
        text_to_copy = sorted_prompts[idx]['example_prompt']
        if copy_to_clipboard(text_to_copy):
            print("\n[Success] Prompt copied to clipboard!")
        else:
            print("\n[Note] Clipboard tools are not installed. To enable auto-copy, install:")
            print("  - Debian/Ubuntu: sudo apt install xclip")
            print("  - Arch Linux:    sudo pacman -S xclip")
            print("  - Fedora/RedHat: sudo dnf install xclip")
            print("  - macOS/Windows: Uses native 'pbcopy' / 'clip'")
            print("\nCopy text manually:\n")
            print(f"--> {text_to_copy}")

def search_prompts(prompt_list: list, term: str) -> list:
    """Pure search function. TODO: Replace with Gemini Semantic Search API."""
    results = []
    term_lower = term.lower()
    for item in prompt_list:
        matched = []
        if term_lower in item.get("name", "").lower(): matched.append("name")
        if term_lower in item.get("example_prompt", "").lower(): matched.append("prompt")
        if term_lower in item.get("description", "").lower(): matched.append("description")
        if matched:
            item_copy = item.copy()
            item_copy["matched_fields"] = matched
            results.append(item_copy)
    return results

def run_search(prompts: list) -> None:
    """Handles search workflow."""
    term = input("\nEnter search term: ").strip()
    if not term: return
    results = search_prompts(prompts, term)
    if not results:
        print("No results found.")
        return
    print(f"\nFound {len(results)} match(es):")
    for item in results:
        print(f"- {item['name']} (Matched: {', '.join(item['matched_fields'])})")
        print(f"  Prompt: \"{item['example_prompt']}\"")

def add_prompt(prompts: list) -> None:
    """Adds a new prompt to the library with structured categories selection."""
    print("\n--- Add a New Prompt ---")
    name = input("Prompt Title: ").strip()
    if not name or not (url := input("Target LLM URL: ").strip()):
        print("Title and Target URL cannot be empty.")
        return
    example_prompt = input("Prompt Text: ").strip()
    description = input("Description: ").strip()
    print("Select Category:\n1) Coding  2) Writing  3) Learning  4) Creative  5) Productivity  6) General")
    category = {"1": "coding", "2": "writing", "3": "learning", "4": "creative", "5": "productivity"}.get(input("Choice (default 6): ").strip(), "general")
    prompts.append({
        "name": name, "url": url, "example_prompt": example_prompt,
        "description": description, "votes": 0, "category": category
    })
    save_prompts(prompts)
    print(f"\nSuccess: '{name}' added!")

def run_voting(prompts: list) -> None:
    """Handles voting workflow."""
    sorted_prompts = print_prompts_list(prompts)
    choice = input("\nEnter prompt number to vote for: ").strip()
    if not choice.isdigit() or not (0 <= (idx := int(choice) - 1) < len(sorted_prompts)):
        print("Invalid number.")
        return
    vote_type = input("Vote type ([u]pvote / [d]ownvote): ").strip().lower()
    target_prompt = sorted_prompts[idx]
    orig_idx = prompts.index(target_prompt)
    if vote_type in ("u", "upvote"):
        prompts[orig_idx]["votes"] += 1
    elif vote_type in ("d", "downvote"):
        prompts[orig_idx]["votes"] -= 1
    save_prompts(prompts)
    print(f"Vote registered for {target_prompt['name']}!")

def main() -> None:
    """Main CLI execution loop."""
    prompts = load_prompts()
    while True:
        print("\n=== wikIA Menu ===")
        print("1) View all")
        print("2) Search prompt")
        print("3) Add prompt")
        print("4) Vote prompt")
        print("5) Exit")
        choice = input("Select an option: ").strip()
        if choice == "1": view_all_prompts(prompts)
        elif choice == "2": run_search(prompts)
        elif choice == "3": add_prompt(prompts)
        elif choice == "4": run_voting(prompts)
        elif choice == "5":
            print("\nGoodbye!")
            break
        else:
            print("\nInvalid choice.")

if __name__ == "__main__":
    main()
