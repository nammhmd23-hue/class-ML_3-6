data=[
    {'studyt':2,'sleep':5,'grade':8},
    {'studyt':4,'sleep':7,'grade':13},
    {'studyt':6,'sleep':7,'grade':17},
    {'studyt':7,'sleep':8,'grade':19},
    {'studyt':3,'sleep':6,'grade':10}
]
def mean(n,nq):
  mean=n//nq
  return(mean)
def meancheck():
  total=0
  total1=0
  total2=0
  q=5
  for x in data:
    total+=x['sleep']
  for y in data:
    total1+=y['studyt']
  for i in data:
    total2+=i['grade']
  a=mean(total,q)
  b=mean(total1,q)
  c=mean(total2,q)
  lists=[a,b,c]
  return(lists)
def inp():
  v=int(input('study:'))
  t=int(input('sleep:'))
  for x in data:
    if x['studyt']==v or x['sleep']==t:
      print(x['grade'])
inp()
