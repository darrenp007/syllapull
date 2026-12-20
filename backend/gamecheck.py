

#results is a list containing 3 sets, 1 for each guess
def count_landed(results):
    counts=[0,0,0]
    for i in range(len(results)):
        for result in results[i].values():
            if result >= 0.75:
                counts[i]+=1
    return counts

def check_win(counts):
    return counts==[4,4,4]