print("=" * 45)
print("          DOCUMENT ANALYSIS REPORT")
print("=" * 45)

sentence = input("Enter a sentence: ")

vowels = 0
consonants = 0
digits = 0
spaces = 0
special = 0

for char in sentence:
    if char.lower() in "aeiou":
        vowels += 1
    elif char.isalpha():
        consonants += 1
    elif char.isdigit():
        digits += 1
    elif char == " ":
        spaces += 1
    else:
        special += 1

words = len(sentence.split())
total_letters = vowels + consonants

if total_letters > 0:
    vowel_percentage = (vowels / total_letters) * 100
else:
    vowel_percentage = 0

print("=" * 45)
print("Sentence:", sentence)
print("Total characters:", len(sentence))

print("\n--- Character Breakdown ---")
print("Words:", words)
print("Vowels:", vowels)
print("Consonants:", consonants)
print("Digits:", digits)
print("Spaces:", spaces)
print("Special characters:", special)

print("\nSummary")
print("Total letters:", total_letters)
print(f"Vowel percentage: {vowel_percentage:.1f}%")

print("Analysis Complete!")
print("=" * 45)