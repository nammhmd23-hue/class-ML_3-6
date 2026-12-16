cafe = [
    {'customers':20,'hours':4,'income':3},
    {'customers':40,'hours':6,'income':6},
    {'customers':60,'hours':8,'income':10},
    {'customers':80,'hours':10,'income':14},
    {'customers':100,'hours':12,'income':19},
    {'customers':120,'hours':14,'income':23},
    {'customers':140,'hours':16,'income':27},
    {'customers':160,'hours':18,'income':32},
    {'customers':180,'hours':20,'income':37}
]
def inp():
    distances=[]
    hour=int(input('hour:'))
    customer=int(input('customer:'))
    for x in cafe:
        distance=abs(x['customers']-customer)/20+abs(x['hours']-hour)
        distances.append({'distance':distance,'income':x['income']})
    distances=sorted(distances,key=lambda x:x['distance'])
    return(distances[:2])
def hourcalc():
    value=inp()
    estimated=(value[0]['income']+value[1]['income'])/2
    print('estimated income:',estimated)
hourcalc()