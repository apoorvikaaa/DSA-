def count_vowel_consonant(s):
    vowels=set("aeiou")
    vowel_count=0
    consonant_count=0
    for ch in s.lower():
        if ch.isalpha():
            if ch in vowels:
                vowel_count+=1
            else:
                consonant_count+=1
    return vowel_count,consonant_count
s="Hello World"
print(count_vowel_consonant(s) )