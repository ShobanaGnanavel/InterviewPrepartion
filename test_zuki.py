def func(calls,k,w):
    # user=defaultdict(list)
    # for id,time in calls:
    #     user[id].append(time)
    res=set()
    i,j=0,len(calls)
    while i<j:
        print(abs(calls[i-1][1]-calls[i][1]))
        if i==0 :
            res.add(calls[i])
        if calls[i][0]==calls[i-1][0]:
            if (calls[i][1] < w or (abs(calls[i][1]-calls[i-1][1])> w or abs(calls[i][1]-calls[i-1][1])< w)):
                res.add(calls[i])
        elif calls[i][0]!=calls[i-1][0]:
            res.add(calls[i])
        i+=1
        
        print(res)
calls = [("u1",1),("u1",2),("u1",3),("u1",10),("u1",11),("u2",2)]
K=3
W=5
print(func(calls,K,W))

def func(calls, k, w):
    user_times = {}
    result = []

    for user, time in calls:
        if user not in user_times:
            user_times[user] = []

        # keep only timestamps inside window
        valid_times = []
        for t in user_times[user]:
            if time - t <= w:
                valid_times.append(t)

        # check violation
        if len(valid_times) < k - 1:
            # safe → accept the call
            valid_times.append(time)
            user_times[user] = valid_times
            result.append((user, time))
        else:
            # violation → reject this call only
            user_times[user] = valid_times

    return result
