# -*- coding: utf-8 -*-
"""
Created on Wed Dec  2 20:22:15 2026

@author: hadic
"""

try :
    with open ("snacks.txt") as file :
        name_L = []
        item_L = []
        n_L = []
        count = 0
        while True:
            line = file.readline()
            if line == '':
                break
            r = line.split(',')
            name = r[0]
            item = r[1]
            try :
                n = int(r[2]) 
            except Exception :
                continue
            count += 1
            name_L.append(name)
            item_L.append(item)
            n_L.append(n)
                
        sold = {}
        for i in range(len(name_L)):
            sold[name_L[i]] = n_L[i]
        kinds = {}
        for i in range(len(item_L)):
            if item_L[i] not in kinds:
                kinds[item_L[i]] = []
            kinds[item_L[i]].append(name_L[i])
    print(count)
    print(f'Sold: {sold}')
    print(f'Kinds: {kinds}')
    print(len(kinds['chips']))  
    
except FileNotFoundError :
    print (" File not found .")
    
with open ('big.txt', 'w') as f:
    for person in sold:
        if sold[person] >= 3:
          f.write(person+ '\n')
    


    
