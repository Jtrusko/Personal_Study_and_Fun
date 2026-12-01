fname = input("Enter file name: ")  # Prompt the user to enter the file name and store it in the 'fname' variable
try:
    fhandle = open(fname)  # Try to open the file specified by 'fname'
except FileNotFoundError:  # If the file is not found, catch the FileNotFoundError exception
    print("File cannot be opened:", fname)  # Print an error message indicating the file could not be opened
    exit()  # Exit the program

count = 0  # Initialize a counter variable to keep track of the number of matching lines
total_confidence = 0.0  # Initialize a variable to store the sum of the confidence values

for line in fhandle:  # Loop through each line in the opened file handle 'fhandle'
    line = line.rstrip()  # Remove any trailing whitespace (like newline characters) from the end of the line
    if line.startswith("X-DSPAM-Confidence:"):  # Check if the current line starts with the specific string "X-DSPAM-Confidence:"
        count = count + 1  # If the line starts with the target string, increment the 'count'
        colon_pos = line.find(':')  # Find the index (position) of the first colon ':' in the current line
        confidence_str = line[colon_pos + 1:].strip()  # Extract the substring after the colon and remove any leading or trailing whitespace
        try:
            confidence = float(confidence_str)  # Try to convert the extracted string to a floating-point number
            total_confidence = total_confidence + confidence  # If the conversion is successful, add the 'confidence' value to the 'total_confidence'
        except ValueError:  # If the conversion to float fails (e.g., the extracted string is not a valid number)
            print("Error converting confidence value:", confidence_str)  # Print an error message indicating the issue
            continue  # Skip to the next iteration of the loop, ignoring the current line

if count > 0:  # Check if at least one line starting with "X-DSPAM-Confidence:" was found
    average_confidence = total_confidence / count  # Calculate the average confidence by dividing the 'total_confidence' by the 'count'
    print("Average spam confidence:", average_confidence)  # Print the calculated average spam confidence
else:  # If no lines starting with "X-DSPAM-Confidence:" were found
    print("No lines found starting with 'X-DSPAM-Confidence:'")  # Print a message indicating that no matching lines were found