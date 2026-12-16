
solar=[
    {'sun':4,'panels':20,'energy':40},
    {'sun':5,'panels':22,'energy':50},
    {'sun':6,'panels':24,'energy':60},
    {'sun':6,'panels':24,'energy':60},
    {'sun':7,'panels':26,'energy':70},
    {'sun':'8','panels':28,'energy':80},
    {'sun':None,'panels':25,'energy':65},
    {'sun':9,'panels':30,'energy':None},
    {'sun':10,'panels':-5,'energy':100}
]
def cleaner(data_s):
    out=[]
    for data in data_s:
        if None not in data.values():
            out.append(data.copy())
    return out
def Int(data_s,targ):
    for data in data_s:
        data[targ]=int(data[targ])
    return data_s
def clone_del(data_s):
    seen_log=[]
    for x in data_s:
        if x not in seen_log:
            seen_log.append(x)
    return seen_log
def validator(data_s):
    out=[]
    for data in data_s:
        if data['panels']<=0:
            continue
        if not 0<=data['sun']<=24:
            continue
        out.append(data)
    return out
def pipeline(data_s):
    before=len(data_s)
    data_s=cleaner(data_s)
    data_s=Int(data_s,'sun')
    data_s=clone_del(data_s)
    data_s=validator(data_s)
    after=len(data_s)
    print('Before cleaning:',before)
    print('After cleaning:',after)
    return data_s
def distance(a,b):
    return abs(a['sun']-b['sun'])+abs(a['panels']-b['panels'])/4
def knn(data_s,sun,panels,k=3):
    distances=[]
    target={'sun':sun,'panels':panels}
    for data in data_s:
        d=distance(data,target)
        distances.append((d,data['energy']))
    distances.sort(key=lambda x:x[0])
    neighbors=distances[:k]
    prediction=sum(x[1] for x in neighbors)/len(neighbors)
    return prediction,neighbors
def decision(energy):
    if energy<50:
        return 'Low'
    elif energy<75:
        return 'Normal'
    else:
        return 'High'
cleaned=pipeline(solar)
prediction,neighbors=knn(cleaned,6.5,26,3)
print('Cleaned dataset:',cleaned)
print('Neighbors:',neighbors)
print('Predicted energy:',prediction)
print('Energy status:',decision(prediction))
