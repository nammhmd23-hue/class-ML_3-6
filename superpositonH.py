
import math
import Mmath
hydrogen = {
    'symbol':'H',
    'atomic_number':1,
    'protons':1,
    'electrons':1,
    'neutrons':0,
    'electron_mass':9.1093837e-31,
    'proton_mass':1.6726219e-27,
    'electron_charge':-1.602176634e-19,
    'proton_charge':1.602176634e-19,
    'elementary_charge':1.602176634e-19,
    'vacuum_permittivity':8.8541878128e-12,
    'planck_constant':6.62607015e-34,
    'reduced_planck_constant':1.054571817e-34,
    'speed_of_light':299792458,
    'bohr_radius':5.29177210903e-11,
    'rydberg_energy':2.179872361e-18,
    'rydberg_energy_ev':13.605693122,
    'nuclear_charge':1
}
a0=hydrogen['bohr_radius']
def wavefunction(r,a0):
    return (1/(math.sqrt(math.pi)*a0**1.5))*math.exp(-r/a0)
def hamiltonian(r):
    hbar=hydrogen['reduced_planck_constant']
    me=hydrogen['electron_mass']
    e=hydrogen['elementary_charge']
    eps0=hydrogen['vacuum_permittivity']
    w=wavefunction(r,a0)
    laplacian=(1/a0**2-2/(a0*r))*w
    kinetic=-(hbar**2/(2*me))*laplacian
    potential=-(e**2/(4*math.pi*eps0*r))*w
    return kinetic+potential
def test_hamiltonian():
    e=hydrogen['elementary_charge']
    for x in [0.5,1,2,3,5]:
        r=x*a0
        w=wavefunction(r,a0)
        H=hamiltonian(r)
        energy=H/w
        energy_ev=energy/abs(e)
        print(x,energy_ev)
        assert abs(energy_ev+13.605693122)<0.000001
    print('Hamiltonian calculated')
test_hamiltonian()
print(wavefunction(0,a0))
print(wavefunction(a0,a0))
print(wavefunction(2*a0,a0))
def probability_density(r):
    psi=wavefunction(r,a0)
    return abs(psi)**2
def density_test():
    for x in [0,0.5,1,2,3]:
        r=x*a0
        print(x,probability_density(r))
density_test()
def radial_probability(r):
    psi=wavefunction(r,a0)
    return 4*math.pi*r**2*abs(psi)**2
def radial_test():
    for x in [0,0.5,1,2,3]:
        r=x*a0
        print(x,radial_probability(r))
radial_test()
def density_finder(r,a0):
    return (4*r**2/a0**3)*math.exp(-2*r/a0)
def test_radial_probability():
    best_r=0
    best_probability=0
    for i in range(1,100001):
        r=i*a0/10000
        P=density_finder(r,a0)
        if P>best_probability:
            best_probability=P
            best_r=r
    print('Maximum radius:',best_r)
    print('Bohr radius:',a0)
    print('Maximum probability density:',best_probability)
    assert abs(best_r-a0)<a0/1000
    print('Radial probability test passed!')
test_radial_probability()
def radial_interval_value(r1,r2):
    if r2>=r1>=0:
        def cdf(r):
            x=r/a0
            return 1-math.exp(-2*x)*(1+2*x+2*x**2)
        return cdf(r2)-cdf(r1)
    raise ValueError('wrong input')
print(radial_interval_value(10*a0,20*a0))
def electron_r():
    return 3*a0/2
def energy_integrand(r):
    return 4*math.pi*r**2*wavefunction(r,a0)*hamiltonian(r)
def e_energy():
    return Mmath.trapezoidal_rule(energy_integrand,0.000001*a0,20*a0,100000)
def kinetic_integrand(r):
    hbar=hydrogen['reduced_planck_constant']
    me=hydrogen['electron_mass']
    psi=wavefunction(r,a0)
    laplacian=(1/a0**2-2/(a0*r))*psi
    return 4*math.pi*r**2*psi*(-hbar**2/(2*me)*laplacian)
def kinetic_energy():
    return Mmath.trapezoidal_rule(kinetic_integrand,0.000001*a0,20*a0,100000)
def potential_intergrand(r):
    e=hydrogen['elementary_charge']
    eps0=hydrogen['vacuum_permittivity']
    wr=wavefunction(r,a0)
    return 4*math.pi*r**2*abs(wr)**2*(-e**2/(4*math.pi*eps0*r))
def potential_energy():
    return Mmath.trapezoidal_rule(potential_intergrand,0.000001*a0,20*a0,100000)
print('Potential energy:',potential_energy())
def total_hamiltonian():
    return kinetic_energy()+potential_energy()
def virial():
    assert abs(potential_energy()+2*kinetic_energy())<1e-22
def H_2s_w(r):
    return 1/(4*math.sqrt(2*math.pi*a0**3))*(2-r/a0)*math.exp(-r/(2*a0))
def prob_dense(r):
    return abs(H_2s_w(r))**2
def rad_dist(r):
    return 4*math.pi*r**2*abs(H_2s_w(r))**2
def test_rad_dist():
    assert rad_dist(0)==0
    assert abs(rad_dist(2*a0))<1e-20
    assert rad_dist(a0)>0
    assert rad_dist(3*a0)>0
    print('2s radial distribution tests passed')
    print(rad_dist(2*a0))
test_rad_dist()
def rad_prob_over_interval(r1,r2):
    return Mmath.trapezoidal_rule(rad_dist,r1,r2,100000)
def test_rad_prob_over_interval():
    assert abs(rad_prob_over_interval(0,30*a0)-1)<0.0001
    p1=rad_prob_over_interval(0,2*a0)
    p2=rad_prob_over_interval(2*a0,30*a0)
    assert abs(p1+p2-1)<0.0001
    print('2s interval probability tests passed')
test_rad_prob_over_interval()
def inter_rad_expected():
    return Mmath.trapezoidal_rule(lambda r:r*rad_dist(r),0,30*a0,100000)
def test_expected_radius_2s():
    expected=6*a0
    calculated=inter_rad_expected()
    print('Expected:',expected)
    print('Calculated:',calculated)
    assert abs(calculated-expected)/expected<0.0001
    print('2s expected radius test passed')
test_expected_radius_2s()
def superpostion_1s_2s(r,a0):
    w(1/math.sqrt(2))*(wavefunction(r,a0)*math.e**(math.sqrt(-1)*e*(hamiltonian(r)*wavefunction(r,a0))))
def rad_prob_P(r,t,a0):
    hbar=hydrogen['reduced_planck_constant']
    E1=-hydrogen['rydberg_energy']
    E2=-hydrogen['rydberg_energy']/4
    psi1=wavefunction(r,a0)
    psi2=H_2s_w(r)
    z1=complex(math.cos(E1*t/hbar),-math.sin(E1*t/hbar))#eulers rule=e**ix=cos(x)+ i*sin(x)
    z2=complex(math.cos(E2*t/hbar),-math.sin(E2*t/hbar))#eulers rule=e**ix=cos(x)+ i*sin(x)
    p=2*math.pi*r**2*abs(psi1*z1+psi2*z2)**2
    return(p)
def test_superposition():
    for t in [0,1e-17,1e-16,1e-15]:
        for x in [0.5,1,2,3,5,10]:
            r=x*a0
            p=rad_prob_P(r,t,a0)
            assert p>=0
            print('time:',t,'radius:',x,'probability density:',p)
    print('Superposition tests passed')
test_superposition()
def test_superposition_normalization():
    for t in [0,1e-17,1e-16,1e-15]:
        total=Mmath.trapezoidal_rule(lambda r:rad_prob_P(r,t,a0),0,50*a0,100000)
        print('Time:',t,'Total probability:',total)
        assert abs(total-1)<0.0001
    print('superposition normalization passed!')
test_superposition_normalization()
def interferance_term(r,t):
    E1=-hydrogen['rydberg_energy']
    E2=-hydrogen['rydberg_energy']/4
    hbar=hydrogen['reduced_planck_constant']
    psi1=wavefunction(r,a0)
    psi2=H_2s_w(r)
    P=2*math.pi*r**2*(psi1**2+psi2**2+2*psi1*psi2*math.cos((E1-E2)*t/hbar))
    return(P)
def test_interference():
    for t in [0,1e-17,1e-16,1e-15]:
        for x in [0.5,1,2,3,5,10]:
            r=x*a0
            p1=rad_prob_P(r,t,a0)
            p2=interferance_term(r,t)
            assert abs(p1-p2)<1e-8*max(abs(p1),1)
    print('interference verification passed')
test_interference()
def superposition_period():
    E1=-hydrogen['rydberg_energy']
    E2=-hydrogen['rydberg_energy']/4
    hbar=hydrogen['reduced_planck_constant']
    T=((2*math.pi*hbar)/(E2-E1))
    return(T)
def test_superposition_period():
    T=superposition_period()
    print('Superposition period:',T,'seconds')
    assert T>0
    print('time evolution test passed')
test_superposition_period()
def time_evolution(r,samples):
    T=superposition_period()
    results=[]
    for n in range(samples+1):
        t=n*T/samples
        P=rad_prob_P(r,t,a0)
        results.append({'time':t,'probability':P})
    return (results)
def test_time_evolution():
    results=time_evolution(a0,100)
    assert len(results)==101
    assert results[0]['time']==0
    assert abs(results[-1]['time']-superposition_period())<1e-30
    print('Time evolution sampling passed')
test_time_evolution()