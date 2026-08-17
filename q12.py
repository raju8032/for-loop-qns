#check wheather he string is palendromic or not 
str = input("spell the word you want to check wheathe it is palendromic or not ")
reversed_word=""
for letter in str:
    reversed_word=letter+reversed_word

if str==reversed_word:
    print(f"{str} is a pal")
else:
    print(f"{str} is not pal")