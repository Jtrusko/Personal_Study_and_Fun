text = "X-DSPAM-Confidence:    0.8475"
pos=text.find('0')
lenght=(len(text))
print(float(text[pos:lenght]))