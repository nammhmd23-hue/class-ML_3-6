laptops=[
    {'ram':4,'ssd':128,'price':15},
    {'ram':8,'ssd':256,'price':25},
    {'ram':8,'ssd':512,'price':32},
    {'ram':16,'ssd':512,'price':45},
    {'ram':16,'ssd':1024,'price':60}
]
def inp():
    delta_ram=[]
    delta_ssd=[]
    ram=int(input('ram:'))
    ssd=int(input('ssd:'))
    for x in laptops:
        delta_ram.append(abs(x['ram']-ram))
        delta_ssd.append(abs(x['ssd']-ssd))
        delta_ram=sorted(delta_ram)
        delta_ssd=sorted(delta_ssd)
    out={'d_ram':delta_ram,'d-ssd':delta_ssd,'ram':ram,'ssd':ssd}
    return(out)
def price_targ():
    price=inp()
    for i in laptops:
        if price['ram']==i['ram'] or price['ssd']==i['ssd']:
            print('estimated laptop price:',i['price'],'million') 
price_targ()

    