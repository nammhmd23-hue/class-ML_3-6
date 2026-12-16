
trains=[
    {'power':100,'capacity':10,'time':60},
    {'power':200,'capacity':10,'time':30},
    {'power':300,'capacity':10,'time':20},
    {'power':100,'capacity':20,'time':120},
    {'power':200,'capacity':20,'time':60},
    {'power':300,'capacity':20,'time':40}]
tests=[
    {'power':150,'capacity':10,'time':40},
    {'power':250,'capacity':20,'time':48},
    {'power':100,'capacity':15,'time':90}]
errors=[]
for test in tests:
    D=[]
    for train in trains:
        d=abs(test['power']-train['power'])/100+abs(test['capacity']-train['capacity'])/10
        D.append({'distance':d,'time':train['time']})
    D=sorted(D,key=lambda x:x['distance'])
    prediction=(D[0]['time']+D[1]['time'])/2
    error=abs(test['time']-prediction)
    errors.append(error)
    print('Actual:',test['time'],'Prediction:',prediction,'Error:',error)
print('MAE:',sum(errors)/len(errors))
