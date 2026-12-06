def response(hey_bob):
    hey_bob = hey_bob.strip()
    hey_bob_sentence = hey_bob[:-1]
    if len(hey_bob) == 0:
        return "Fine. Be that way!"
    elif hey_bob.endswith("?"):
        if hey_bob_sentence.isupper():
            return "Calm down, I know what I'm doing!"
        else:
            return "Sure."
    elif hey_bob.isupper():
        return "Whoa, chill out!"
    else:
        return "Whatever."