
infile = open("input.txt", "r")
data_read = infile.readlines()
infile.close()


for line in data_read:
    words = line.strip().split()
    new_line = " ".join(words[::-1])      
    print(new_line)


outfile = open("output.txt", "w")
for line in data_read:
    words = line.strip().split()
    new_line = " ".join(words[::-1])
    outfile.write(new_line + "\n")
outfile.close()


text = "".join(data_read)

print("character count :", len(text))
print("word count:", len(text.split()))
