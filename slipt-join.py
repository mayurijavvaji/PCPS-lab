s = input("Enter a sentence: ")

words = s.split()

reverse = words[::-1]

result = " ".join(reverse)

print("Reversed sentence:", result)