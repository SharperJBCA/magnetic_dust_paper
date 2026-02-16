import numpy as np 
from matplotlib import pyplot as plt 
import healpy as hp 


def plot_spectrum(components, out_dir):
    """
    Plot spectrum of every pixel in all maps
    """

    print('HELLO', out_dir)

    nside = 16
    npix = 12*nside**2
    nu_plot = np.logspace(0,3,100)
    component_names = list(components.keys())
    n_components = len(component_names)
    data = np.zeros((n_components,nu_plot.size, npix)) 
    for j, (k,v) in enumerate(components.items()):

        for i in range(nu_plot.size):
            data[j,i] += v['component'].evaluate(nu_ghz=nu_plot[i],
                                        T=v['template'],
                                        params=v['params'])['I']

    #for ipix in range(npix):
    ipix = 0
    for i in range(n_components):
        hi = np.percentile(data[i,:,:],95,axis=1)
        lo = np.percentile(data[i,:,:],5,axis=1)
        plt.fill_between(nu_plot,lo,hi,alpha=0.75,label=component_names[i])
        #plt.plot(nu_plot,data[i,:,ipix],label=component_names[i])
            
    plt.legend()
    plt.yscale('log')
    plt.xscale('log')
    plt.ylim(np.max(data)*1e-9,np.max(data))
    plt.savefig(f'{out_dir}/intensity_spectrum.png')
    plt.close()

    nside = 16
    npix = 12*nside**2
    nu_plot = np.logspace(0,3,100)
    print('hello')
    component_names = list(components.keys())
    n_components = len(component_names)
    data = np.zeros((n_components,nu_plot.size, npix)) 
    for j, (k,v) in enumerate(components.items()):

        for i in range(nu_plot.size):
            Q = v['component'].evaluate(nu_ghz=nu_plot[i],
                                        T=v['template'],
                                        params=v['params']).get('Q',0)
            U = v['component'].evaluate(nu_ghz=nu_plot[i],
                                        T=v['template'],
                                        params=v['params']).get('U',0)
            data[j,i,:] = np.sqrt(Q**2 + U**2)

    #for ipix in range(npix):
    ipix = 0
    for i in range(n_components):
        hi = np.percentile(data[i,:,:],95,axis=1)
        lo = np.percentile(data[i,:,:],5,axis=1)
        plt.fill_between(nu_plot,lo,hi,alpha=0.75,label=component_names[i])
            
    plt.legend()
    plt.yscale('log')
    plt.xscale('log')
    plt.ylim(np.max(data)*1e-9,np.max(data))
    plt.savefig(f'{out_dir}/polarisation_spectrum.png')
    plt.close()


