#same as chapeter 11 assignment but compacted
import re
print(sum([int(x) for x in re.findall('[0-9]+', open('regex_sum_2201949.txt').read())]))
#sums up all the interger casted x values for every x in the refindall
#the re.findall('[0-9]+, opens the file, and reads it

