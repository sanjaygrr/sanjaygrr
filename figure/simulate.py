"""Simulate the Brunel (2000) network, g=6, external drive 4x threshold, 700 ms."""
import numpy as np
from brian2 import *
prefs.codegen.target='cython'
g,rel=6.0,4.0
seed(7);np.random.seed(7)
tau=20*ms;theta=20*mV;Vr=10*mV;J=.1*mV
G=NeuronGroup(12500,'dv/dt=-v/tau:volt (unless refractory)',threshold='v>theta',reset='v=Vr',refractory=2*ms,method='exact')
G.v='rand()*theta'
nu=rel*theta/(J*1000*tau)
P=PoissonInput(G,'v',N=1000,rate=nu,weight=J)
a=Synapses(G[:10000],G,on_pre='v+=J',delay=1.5*ms);a.connect(p=.1)
b=Synapses(G[10000:],G,on_pre='v-=g*J',delay=1.5*ms);b.connect(p=.1)
s=SpikeMonitor(G)
V=[]
@network_operation(dt=.1*ms)
def rec():
    v=np.asarray(G.v)*1e3; V.append((v.mean(),v.std()))
net=Network(G,P,a,b,s,rec);net.run(700*ms)
np.savez('network.npz',t=np.asarray(s.t)*1e3,i=np.asarray(s.i),V=np.array(V))
print(s.num_spikes,'spikes')
