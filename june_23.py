#4.most frequent word in a string
# def most_frequent_word(st):
#     words =st.split()
#     freq = {}
#     for word in words:
#        if word not in freq:
#            freq[word]=1
#        else:
#            freq[word]=freq[word]+1
    
           
# str = "python java python c java python sql java"
# print(most_frequent_word(str))
 #compress string
# input_string = "aaabbbccdaa"
# def compress_string(st):
#     compressed = ""
#     count = 1
#     for i in range(1, len(st)):
#         if st[i] == st[i - 1]:
#             count += 1
#         else:
#             compressed += st[i - 1] + str(count)
#             count = 1
#     compressed += st[-1] + str(count)
#     return compressed
# print(compress_string(input_string))
#



def highest_salary(empty):
    return empty.values()





empty_dict = {101:50000,102:75000,103:45000,104:90000}
print(highest_salary(empty_dict))





