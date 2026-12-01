import os

ENTRY = "TypeScript builds a fortress of strict types, then hands you any, the trapdoor through which JavaScript sneaks back in wearing a fake moustache."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

if __name__ == "__main__":
    main()
