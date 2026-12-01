fname = input("Enter file name: ")
try:
    fh = open(fname) #opens the file name
    lst = list() #sets a lst to list
    for line in fh: #for loop to go through each line in the file
        line = line.rstrip()   #strips any whitespace in the file
        words = line.split() #sets a new list of words for each word at every space split
        for word in words: #runs through each word in the list of words
            if word not in lst: #if the word is not in the list: lst
                lst.append(word) #add each word that is not already in the list to the lst
    fh.close() #close the file handle
    lst.sort() #sort the list
    print(lst) #print the list
except FileNotFoundError:
    print("File cannot be opened:", fname)

