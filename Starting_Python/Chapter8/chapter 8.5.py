fname = input("Enter file name: ")

if len(fname) < 1:
    fname = "mbox-short.txt"

try:
    fh = open(fname)
except FileNotFoundError:
    print("File cannot be opened:", fname)
    exit()

count = 0

for line in fh:
    line = line.rstrip()
    if line.startswith("From "):
        words = line.split()
        if len(words) > 1:
            sender_email = words[1]
            print(sender_email)
            count = count + 1

fh.close()
print("There were", count, "lines in the file with From as the first word")