def counting_char(str):
    result={}
    # str=str.strip()
    s=set(str)
    for data in s:
        if data !=' ':
            result[data]=str.count(data)
    return result

def reverse_char(str):
    result =list(str)
    reverse= result[::-1]
    return "".join(reverse)
print(reverse_char('Hello world'))


