dict1={
   'name':'saket',
   'age': 20,
}

dict2={
    'stream':'BCA',
    'sec':'A'
}

merged_dict = {**dict1, **dict2} #merging dict1 and dict2
print(merged_dict)