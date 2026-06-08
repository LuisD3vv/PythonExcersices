

def swap_case(s):
    per_word = s.split(" ")
    all_words = []    

    for word in per_word:
        new_word = ""
        for letter in word:
            if letter in ['.','"'] or letter.isdigit():
                new_word += letter
            elif letter.isupper():
                new_word += letter.lower()
            elif letter.islower():
                new_word += letter.upper()
            else:
                new_word += letter
        all_words.append(new_word)

    return  " ".join(all_words)

if __name__ == '__main__':
    s = input()
    result = swap_case(s)
    print(result)