questions = [
    {'q1': 'Are you an established presence in your industry domestically?'},
    {'q2': 'How extensive is your current domestic sales outreach?'},
    {'q3': 'How do you sell and distribute your products in the domestic market?'},
    {'q4': 'Do you customarily conduct market research and planning for your domestic operations?'},
    {'q5': 'To what extent do you advertise and promote your products in the domestic market?'},
    {'q6': 'Do any of your current managers or staff have export marketing or sales expertise?'},
    {'q7': 'Has your company received any unsolicited inquiries from foreign firms?'},
    {'q8': 'Could you promptly fill any new export orders from present inventory or other sources?'},
    {'q9': 'How would you handle any new or additional export business within your organization?'},
    {'q10': 'What is the current status of your export activity?'},
    {'q11': 'Is your top management committed to exporting as a new or expanded area of activity?'},
    {'q12': 'How much per year could you afford to spend on export development?'},
    {'q13': 'How long would your management be willing to wait to achieve acceptable export results?'},
    {'q14': 'Have domestic sales of your product grown over the past 3 years (average per year)?'},
    {'q15': "What is your product's current share of the domestic market?"},
    {'q16': 'Is your product price-competitive in the domestic market?'},
    {'q17': 'What payment terms would you be willing to offer reputable foreign buyers?'},
    {'q18': 'Does your product compare favorably with domestic competitors in features and benefits?'},
    {'q19': 'Would you be willing to adapt your product and/or packaging to better suit foreign markets?'},
    {'q20': 'Is your product costly to transport over long distances?'},
    {'q21': 'Is any special training required to assemble, install or operate your product?'},
    {'q22': 'Does your product require any special technical support or after sale service?'},
    {'q23': 'Can your product tolerate harsh or widely varying environmental conditions?'}
]
def ask():
    ans=[]
    for x in range(len(questions)):
        print('please answer with 0-3 where 0 is my product doesnt have it and 3 is my product/company has the max amount of it')
        print(questions[x])
        a=int(input(''))
        while a>3 or a<0:
            print('wrong input')
            x-=1
            print(questions[x+1])
            a=int(input(''))
        ans.append(a)
        score=0
    ranking=''
    for x in range(len(questions)):
        if ans[x]==0:
            score-=5
        elif ans[x]==2:
            score+=5
        elif ans[x]==3:
            score+=10
    if score<-100:
        ranking='not exportable at all'
    elif score<-10:
        ranking='not exportable but exportable with alot of improvements'
    elif score<50:
        ranking='exportable with some improvements'
    elif score<150:
        ranking='exportable with really little improvements needed'
    else:
        ranking='exportable'
    return(ranking)
print(ask())        
            
    
        
        
