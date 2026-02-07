# a = [1,3,2,4,1,2,5,6,6] Remove duplicate

def remove_duplicate(num):
    # return set(num)
    lst=[]
    for i in num:
        if i not in lst:
            lst.append(i)
    return lst

a = [1,3,2,4,1,2,5,6,6]
# print(remove_duplicate(a))

# "Feb 25 2020 4:20PM"
# import pandas as pd
from datetime import datetime
dt = datetime.strptime('Feb 25 2020 4:20PM', '%b %d %Y %I:%M%p')
print(type(dt))

GermanCars = {'Company': ['Ford', 'Mercedes', 'BMV', 'Audi'], 'Price': [23845, 171995, 135925 , 71400]} 
japaneseCars = {'Company': ['Toyota', 'Honda', 'Nissan', 'Mitsubishi '], 'Price': [29995, 23600, 61500 , 58900]}
# concatinate into dataframes
# cars={
#     'company'=['Germany','japnese'],
#     'cars'=[Ford', 'Mercedes', 'BMV', 'Audi']
# }

def concat_dict(GermanCars,japaneseCars):
    # out_dict={}
    # lst=[cmp1,cmp2]
    # out_dict['Cars'] = ""
    # out_dict['prices'] = ""
    
        
    # for key1,val1 in cmp1.allitems:
        # cmp=
    final_output = {
    'cars': ['German', 'Japan'],
    'Company': GermanCars['Company'] + japaneseCars['Company'],
    'Price': GermanCars['Price'] + japaneseCars['Price']
}

    return final_output

print(concat_dict(GermanCars,japaneseCars))