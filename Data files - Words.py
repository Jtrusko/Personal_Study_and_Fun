#use words.txt to run the code
try:
    fname = input("Enter file name: ")
except:
    print('File not found.')
    exit()
fh = open(fname)
for line in fh:
    line=line.rstrip() #removes any whitespaces
    print(line)