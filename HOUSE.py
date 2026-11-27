houses=[
{'location':'Qasr Dasht Street','price':180000,'area':120,'floors':2,'built_year':2015},
{'location':'Maali Abad Boulevard','price':270000,'area':180,'floors':3,'built_year':2018},
{'location':'Zand Boulevard','price':95000,'area':95,'floors':1,'built_year':2005},
{'location':'Chamran Boulevard','price':165000,'area':150,'floors':2,'built_year':2012},
{'location':'Afif Abad Street','price':315000,'area':210,'floors':3,'built_year':2021},
{'location':'Molla Sadra Street','price':99000,'area':110,'floors':1,'built_year':2008},
{'location':'Hafez Street','price':215000,'area':165,'floors':2,'built_year':2016},
{'location':'Eram Boulevard','price':145000,'area':130,'floors':2,'built_year':2010},
{'location':'Pasdaran Boulevard','price':400000,'area':250,'floors':4,'built_year':2023},
{'location':'Saadi Street','price':75000,'area':85,'floors':1,'built_year':2000},
{'location':'Lotfali Khan Zand Street','price':175000,'area':140,'floors':2,'built_year':2014},
{'location':'Modares Boulevard','price':290000,'area':190,'floors':3,'built_year':2019},
{'location':'Amir Kabir Boulevard','price':105000,'area':105,'floors':1,'built_year':2007},
{'location':'Sattarkhan Street','price':225000,'area':175,'floors':2,'built_year':2017},
{'location':'Farhang Shahr','price':350000,'area':220,'floors':3,'built_year':2022},
{'location':'Zargari Boulevard','price':110000,'area':115,'floors':1,'built_year':2009},
{'location':'Tachara Boulevard','price':195000,'area':155,'floors':2,'built_year':2013},
{'location':'Haft Tanan Boulevard','price':155000,'area':135,'floors':2,'built_year':2011},
{'location':'Daneshjoo Boulevard','price':490000,'area':280,'floors':4,'built_year':2024},
{'location':'Taleghani Street','price':85000,'area':90,'floors':1,'built_year':2002},
{'location':'Qasr Dasht Street','price':190000,'area':145,'floors':2,'built_year':2015},
{'location':'Maali Abad Boulevard','price':320000,'area':200,'floors':3,'built_year':2020},
{'location':'Zand Boulevard','price':105000,'area':100,'floors':1,'built_year':2006},
{'location':'Chamran Boulevard','price':210000,'area':160,'floors':2,'built_year':2016},
{'location':'Afif Abad Street','price':370000,'area':230,'floors':3,'built_year':2023},
{'location':'Molla Sadra Street','price':125000,'area':125,'floors':1,'built_year':2010},
{'location':'Hafez Street','price':235000,'area':170,'floors':2,'built_year':2018},
{'location':'Eram Boulevard','price':165000,'area':145,'floors':2,'built_year':2012},
{'location':'Pasdaran Boulevard','price':520000,'area':300,'floors':4,'built_year':2025},
{'location':'Saadi Street','price':65000,'area':80,'floors':1,'built_year':1998},
{'location':'Lotfali Khan Zand Street','price':200000,'area':155,'floors':2,'built_year':2014},
{'location':'Modares Boulevard','price':285000,'area':185,'floors':3,'built_year':2019},
{'location':'Amir Kabir Boulevard','price':110000,'area':110,'floors':1,'built_year':2008},
{'location':'Sattarkhan Street','price':225000,'area':165,'floors':2,'built_year':2017},
{'location':'Maali Abad Boulevard','price':310000,'area':195,'floors':3,'built_year':2021},
{'location':'Zand Boulevard','price':110000,'area':105,'floors':1,'built_year':2009},
{'location':'Chamran Boulevard','price':250000,'area':180,'floors':2,'built_year':2018},
{'location':'Afif Abad Street','price':430000,'area':260,'floors':3,'built_year':2023},
{'location':'Molla Sadra Street','price':130000,'area':125,'floors':1,'built_year':2010},
{'location':'Hafez Street','price':205000,'area':160,'floors':2,'built_year':2016},
{'location':'Eram Boulevard','price':150000,'area':140,'floors':2,'built_year':2011},
{'location':'Farhang Shahr','price':390000,'area':240,'floors':3,'built_year':2022},
{'location':'Zargari Boulevard','price':120000,'area':120,'floors':1,'built_year':2011},
{'location':'Tachara Boulevard','price':220000,'area':175,'floors':2,'built_year':2015},
{'location':'Haft Tanan Boulevard','price':170000,'area':150,'floors':2,'built_year':2013},
{'location':'Daneshjoo Boulevard','price':550000,'area':320,'floors':4,'built_year':2024},
{'location':'Taleghani Street','price':95000,'area':100,'floors':1,'built_year':2004},
{'location':'Qasr Dasht Street','price':160000,'area':135,'floors':2,'built_year':2012},
{'location':'Pasdaran Boulevard','price':510000,'area':290,'floors':4,'built_year':2025},
{'location':'Saadi Street','price':115000,'area':115,'floors':1,'built_year':2006}
]
import numpy
import pandas
def mean():
    mh=[]
    for i in range(len(houses)):
        mh.append(houses[i]['price'])
    return(numpy.mean(mh))
def pricer():
    hmean=mean()/2
    for g in range(len(houses)):
        if houses[g]['price'] > mean():
            houses[g]['pricer']='high'
        elif houses[g]['price'] > hmean:
            houses[g]['pricer']='med'
        else:
            houses[g]['pricer']='low'
def ask():
    ghouse=[]
    b=int(input('enter your targeted amount of floors'))
    c=input('enter the targeted location')
    d=int(input('enter the targeted area of your targeted house'))
    e=int(input('enter the targeted build year'))
    ghouse.append({'floors':b,'location':c,'area':d,'built_year':e})
    for x in range(len(houses)):
        for y in houses:
            for i in ghouse:
                if houses[x]['floors']==ghouse[0]['floors'] or houses[x]['location']==ghouse[0]['location'] or houses[x]['built_year']==ghouse[0]['built_year'] or houses[x]['area']==ghouse[0]['area']:
                    ghouse[0]['pricer']=houses[x]['pricer']
    if ghouse[0]['pricer']=='low':
        print('house estemaited price is lower than',mean()/2)
    elif ghouse[0]['pricer']=='med':
        print('house estemieted price is',mean(),'to',mean()/2)
    else:
        print('house estemeited price is higher than',mean())
mean()
pricer()
ask()
