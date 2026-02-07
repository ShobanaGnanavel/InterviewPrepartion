nums = [1,2,3,4,5,6,7,8,9,10]
window = 3

output = []

for i in range(len(nums)):
    if i < window - 1:
        output.append("null")
    else:
        expr = "(" + "+".join(map(str, nums[i-window+1:i+1])) + ")/3"
        output.append(expr)
# print(output)
# Pretty print
data="["
# print("[")
for item in output:
    # print(f"  {item},")
    data+=f"  {item},"
# print("]")
data+="]"
print(data)