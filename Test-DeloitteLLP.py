#input=[1,3,4,7,8,2,6,9]
#output=[[1,3,7],[1,4,6],[3,8],[4,7],[2,9]]

def main(arr,target):
    result=[]

    #two
    seen=set()
    for num in arr:
        if target-num in seen:
            result.append([num,target-num])
        seen.add(num)
    
    #three
    arr.sort()
    n=len(arr)
    for i in range(n-2):
        left=i+1
        right=n-1
        while left<right:
            cur_sum=arr[i]+arr[left]+arr[right]
            if cur_sum==target:
                result.append([arr[i],arr[left],arr[right]])
                left+=1
                right+=1
            elif cur_sum<target:
                left+=1
            else:
                right-=1
    return result

print(main([1,3,4,7,8,2,6,9],11))

