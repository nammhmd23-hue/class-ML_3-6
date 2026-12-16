programmers=[
{'experience':1,'languages':1,'projects':2,'salary':15},
{'experience':2,'languages':2,'projects':5,'salary':25},
{'experience':3,'languages':2,'projects':8,'salary':35},
{'experience':4,'languages':3,'projects':10,'salary':45},
{'experience':5,'languages':3,'projects':15,'salary':60},
{'experience':7,'languages':4,'projects':20,'salary':80},
{'experience':10,'languages':5,'projects':30,'salary':120}
]
def mean(n,nq):
    return(sum(n)/nq)
def inp_delta(dat):
    out=[]
    exp=int(input('experience:'))
    lang=int(input('languages:'))
    pro=int(input('projects:'))
    for data in dat:
        distance=abs(data['experience']-exp)+abs(data['languages']-lang)+abs(data['projects']-pro)/5
        out.append({'distance':distance,'salary':data['salary']})
    return out
def out(dat):
    distances=sorted(inp_delta(dat),key=lambda x:x['distance'])
    nearest=distances[:3]
    salaries=[x['salary'] for x in nearest]
    print('estimated salary:',mean(salaries,3),'million')
out(programmers)
