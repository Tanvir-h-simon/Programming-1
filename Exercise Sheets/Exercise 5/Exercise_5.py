def letter_frequency(text):
    freq = {}

    for ch in text.lower():
        if ch.isalpha():  # Skip spaces, special characters and digits
            if ch not in freq:
                freq[ch] = 1
            else:
                freq[ch] += 1

    return freq

str = "Monty Python"
freq = letter_frequency(str)
# print(freq)

freq = sorted(freq.items(), key=lambda item: (-item[1], item[0])) # Sort by frequency, then alphabetically
print(freq)