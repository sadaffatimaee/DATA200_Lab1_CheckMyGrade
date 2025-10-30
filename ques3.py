str1 = """ The team leader repeatedly repeated the same instructions over and over again to the team, 
but the team still made the same mistake again. Despite the team leader's repeated instructions, 
the team still made the same mistake."""
#covert the above string into lowercase
lower_case=str1.lower() 
#purges all the punctuations 
for ch in ".,'":
    lower_case=lower_case.replace(ch, "")
wordssplit=lower_case.split()#splitted into a list of words 
#store counts by creating an empty dictionary
counts={}
for w in wordssplit:
    if w in counts:
        counts[w]= counts[w]+1
    else:
        counts[w]=1
print("word\tcount")#prints the row heaadings 
for word, cnt in counts.items():
    print(word, "\t", cnt)




