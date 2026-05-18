#write a program to reverse each word in a string
def ReverseString(s):
    words = s.split()
    reversed_words = [word[::-1] for word in words]
    return ' '.join(reversed_words)
input_string = input("Enter a string: ")
reversed_string = ReverseString(input_string)
print("Reversed string:", reversed_string)