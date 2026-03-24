def length_of_string():
    text = "Mark Thomas F. Canceran"  
    length = len(text)
    print("The string is:", text)
    print("The length of the string is:", length)

length_of_string()

def count_characters():
    text = "Mark Thomas F. Canceran"   # <- your string
    count = 0

    for char in text:
        count += 1

    print("The string is:", text)
    print("Number of characters:", count)
 
count_characters()

def replace_first_char():
    text = "Mississippi "  

    first_char = text[0]
    new_string = first_char

    for char in text[1:]:
        if char == first_char:
            new_string += '$'
        else:
            new_string += char

    print("Original string:", text)
    print("Modified string:", new_string)

replace_first_char()

def swap_strings():
    str1 = "Mark Thomas"
    str2 = "Canceran"

    new_str1 = str2[:2] + str1[2:]
    new_str2 = str1[:2] + str2[2:]

    result = new_str1 + " " + new_str2

    print("Original strings:")
    print(str1, "|", str2)

    print("\nSwapped result:")
    print(result)

swap_strings()

def concat_four_variables():
    a = "Mark"
    b = "Thomas"
    c = "F."
    d = "Canceran"

    result = a + " " + b + " " + c + " " + d
    print("Concatenated string:", result)


concat_four_variables()

def concat_strings():
    str1 = "Mark"
    str2 = "Canceran"

   
    result = str1 + " " + str2
    print("Concatenated string:", result)


concat_strings()

def name_age_paragraph():
    name = "Mark Thomas F. Canceran"
    age = "18"
   
    paragraph = "My name is " + name + " and I am " + age + " years old."
    print(paragraph)

name_age_paragraph()
