def trapezoidal_rule(function,a,b,n):
    dx=(b-a)/n
    total=(function(a)+function(b))/2
    for i in range(1,n):
        x=a+i*dx
        total+=function(x)
    return total*dx