dict1={

     "raj kamal": 5,
     "saket":28,
     "ritesh":103,
     "ashutosh":58,
     "pandit ji":139
    }


sorted_dict = dict(sorted(dict1.items(), key= lambda item: item[1]))
print(sorted_dict)

