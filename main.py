
import secrets
from mnemonic import Mnemonic
from datetime import datetime


LANGUAGES = {
    "1": "english",
    "2": "french",
    "3": "italian",
    "4": "spanish",
    "5": "czech",
    "6": "portuguese",
    "7": "japanese",
    "8": "korean",
    "9": "chinese_simplified",
    "10": "chinese_traditional"
}

WORD_COUNTS = {
    "1": 12,
    "2": 15,
    "3": 18,
    "4": 21,
    "5": 24
}

ENTROPY_SIZES = {
    12: 128,
    15: 160,
    18: 192,
    21: 224,
    24: 256
}


def generate_seed_phrase(language, word_count):

    mnemo = Mnemonic(language)

    entropy_size = ENTROPY_SIZES[word_count]

    entropy = secrets.token_bytes(entropy_size // 8)

    phrase = mnemo.to_mnemonic(entropy)

    if not mnemo.check(phrase):
        raise RuntimeError("BIP39 checksum validation failed!")

    return phrase, entropy.hex()


def save_to_file(results, language, word_count):

    filename = "bip39_generated_seeds.txt"

    with open(filename, "w", encoding="utf-8") as file:

        file.write("=" * 65 + "\n")
        file.write("BIP39 SEED PHRASE GENERATOR\n")
        file.write("=" * 65 + "\n")

        file.write(f"Date: {datetime.now()}\n")
        file.write(f"Language: {language}\n")
        file.write(f"Word Count: {word_count}\n")
        file.write(f"Total Generated: {len(results)}\n")

        file.write("=" * 65 + "\n\n")

        for index, (phrase, entropy) in enumerate(results, 1):

            file.write(f"SEED PHRASE #{index}\n")
            file.write("-" * 40 + "\n")

            file.write(phrase + "\n\n")

            file.write(f"Entropy: {entropy}\n")
            file.write("Checksum: VALID\n")

            file.write("\n" + "=" * 65 + "\n\n")

    return filename


def main():

    print("=" * 65)
    print("             BIP39 SEED PHRASE GENERATOR")
    print("=" * 65)

    print("\nAVAILABLE LANGUAGES:")

    for key, language in LANGUAGES.items():
        print(f"{key}. {language}")

    language_choice = input("\nSelect language: ").strip()

    if language_choice not in LANGUAGES:
        print("Invalid language selection!")
        return

    language = LANGUAGES[language_choice]

    print("\nAVAILABLE WORD COUNTS:")

    for key, count in WORD_COUNTS.items():
        print(f"{key}. {count} words")

    word_choice = input("\nSelect word count: ").strip()

    if word_choice not in WORD_COUNTS:
        print("Invalid word count!")
        return

    word_count = WORD_COUNTS[word_choice]

    try:
        total = int(input("\nHow many seed phrases to generate? "))

        if total < 1:
            print("Please enter a number greater than zero!")
            return

        if total > 100000:
            print("Maximum allowed generation: 100000")
            return

    except ValueError:
        print("Invalid number!")
        return

    print("\nGenerating seed phrases...\n")

    results = []

    for i in range(total):

        phrase, entropy = generate_seed_phrase(
            language,
            word_count
        )

        results.append((phrase, entropy))

        print(f"[{i + 1}/{total}] Generated successfully")

    filename = save_to_file(
        results,
        language,
        word_count
    )

    print("\n" + "=" * 65)
    print("GENERATION COMPLETED!")
    print("=" * 65)

    print(f"Language:       {language}")
    print(f"Word Count:     {word_count}")
    print(f"Total Generated: {total}")
    print(f"Checksum:       All Valid")
    print(f"Saved File:     {filename}")

    print("\nAll seed phrases saved successfully!")


if __name__ == "__main__":
    main()
