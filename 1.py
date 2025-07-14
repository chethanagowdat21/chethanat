def vowel_consonants(s):
    vowels='aeiouAEiOU'
    vowel_count=0
    consonant_count=0
    for char in s :
        if char.isalpha():
            if char in vowels:
                vowel_count+=1
            else:
                consonant_count+=1
    return vowel_count,consonant_count
sss=input('enter the string ')
vowels,consonants=vowel_consonants(sss)
print("number of vowels",vowels )
print("number of consonanats",consonants)