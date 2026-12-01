fname=input('Please enter the file name: ')
count=0
total_conf=0
try:
    fh=open(fname)
except:
    print('There was an error with the data file.')
for line in fh:
    if line.startswith('X-DSPAM-Confidence:'): #looks for the start of the line with a string
        count=count+1 #if found add to the count
        col_pos=line.find(':') #find the position of the ':' to find where to start the # calculation
        confidence_str = line[col_pos + 1:].strip() #grabs the str to the end of the line and strips white space
        try:
            conf=float(confidence_str) #converts the confidence string to a float
            total_conf=total_conf+conf #adds the conf floats up into a sum
        except:
            print('There was an error computing.')
avgspam=(total_conf/count) # finds the average of the confidence values
print('Average spam confidence:', avgspam)
