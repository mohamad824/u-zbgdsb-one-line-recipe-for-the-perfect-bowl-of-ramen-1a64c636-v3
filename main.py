import os

ENTRY = "Simmer 1L chicken stock 20 min with ginger, garlic, spring-onion whites and a parmesan rind; whisk in 2 tbsp miso, 1 tbsp soy, 1 tsp sesame oil and chilli crisp; boil fresh ramen noodles 90 seconds, drain straight into bowls, ladle broth over, top with a 6.5-minute egg, sweetcorn, nori and spring-onion greens - and bloom the chilli oil in the hot empty bowl first so the whole bowl smells toasted."

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")
MAX_CHARS = 500


def write_entry():
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")
    if len(ENTRY) > MAX_CHARS:
        raise ValueError("entry exceeds the 500-character limit")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    os.chmod(OUTPUT_PATH, 0o644)


def main():
    write_entry()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
