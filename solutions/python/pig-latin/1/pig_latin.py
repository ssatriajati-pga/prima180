def translate(text):
    vowels = "aeiou"

    def translate_word(word):
        if not word:
            return word

        # Rule 1
        if word[0] in vowels or word.startswith(("xr", "yt")):
            return word + "ay"

        i = 0

        while i < len(word):

            # Rule 3: qu
            if word[i:i+2] == "qu":
                i += 2

            # Rule 4: y acts as a vowel, but not at index 0
            elif word[i] == "y" and i > 0:
                break

            # Rule 2: first vowel
            elif word[i] in vowels:
                break

            else:
                i += 1

        return word[i:] + word[:i] + "ay"

    return " ".join(translate_word(word) for word in text.split())