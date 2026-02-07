# Input: [('apple', 5), ('banana', 3), ('apple', 2), ('orange', 5), ('banana', 4)]
def test(lst):
    temp={}
    for key, value in lst:
        temp[key] = temp.get(key, 0) + value

    # for data in lst:
    #     if data[0] not in temp:
    #         temp[data[0]]=data[1]
    #     else:
    #         out =temp[data[0]]+data[1]
    #         temp[data[0]]=out

    return temp

print(test([('apple', 5), ('banana', 3), ('apple', 2), ('orange', 5), ('banana', 4)]))

def sorting_dict(lst):
    # for data in lst:
    sort_author= sorted(lst,key=lambda x: x['author'])
    sort_title= sorted(sort_author,key= lambda x: x['title'])
    sort_year=sorted(sort_title,key=lambda x: x['year'],reverse=True)

    for books in sort_year:
        print(books)

    # sorted_books= sorted(lst,key=lambda x:(x['author'],x['title'],-x['year']))

    # for books in sorted_books:
    #     print(books)


Input = [{'title': 'Book A', 'author': 'Author X', 'year': 2005}, 
{'title': 'Book B', 'author': 'Author X', 'year': 2007}, 
{'title': 'Book A', 'author': 'Author X', 'year': 2008}]

sorting_dict(Input)