movies = [
    {'ads': 2, 'rating': 4, 'tickets': 40},
    {'ads': 4, 'rating': 5, 'tickets': 70},
    {'ads': 6, 'rating': 6, 'tickets': 110},
    {'ads': 8, 'rating': 7, 'tickets': 160},
    {'ads': 10, 'rating': 8, 'tickets': 230},
    {'ads': 12, 'rating': 9, 'tickets': 320}
]
def mean(dat):
    sum1=0
    for movie in dat:
        sum1+=movies[movie['label']]['tickets']
    return sum1/len(dat)
def inp_delta():
    label=0
    delta=[]
    ads=int(input('ads:'))
    rating=int(input('rating:'))
    K=int(input('K:'))
    if K<1 or K>len(movies):
        print('Invalid K')
        return None
    for movie in movies:
        a=lambda x,y:abs(x-y)
        distance=a(movie['ads'],ads)/2+a(movie['rating'],rating)
        delta.append({'label':label,'distance':distance})
        label+=1
    delta=sorted(delta,key=lambda x:x['distance'])
    return [delta[:K],ads,rating]
def out():
    dat=inp_delta()
    if dat is None:
        return
    print(mean(dat[0]))
while True:
    try:
        out()
    except ValueError:
        print('Invalid input')