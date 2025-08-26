
# creating and aadding value to a file
with open("input.txt","w") as file:
  
  file.write("Hey,there.\n")
  file.write("My name is Mary\n")
  file.write("I am from Kenya\n")
  file.write("Am a little short\n")
  file.write("I love eating and sleeping\n")

 # reading the content of input.txt
with open("input.txt", "r") as file:
    content = file.read()
 # counting the number of words
word_count = len(content.split())

 #Converting all text to uppercase
modified_text = content.upper()

 #writting into output.txt
with open("output.txt","w") as file:
   file.write("=== MODIFIED TEXT ===\n")
   file.write(modified_text + "\n")
   file.write(f"\nword count: {word_count}\n")
print(modified_text)
print(word_count)
print("output.txt created successfully with processed text and word count")



          
