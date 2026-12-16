import numpy as np
def features(window):
    down, up = np.array(window).T
    hold = up-down
    gap = np.clip(np.diff(down),0,2000)
    flight = np.clip(down[1:]-up[:-1],-1000,2000)
    result = {'overlap': float(np.mean(flight<0))}
    for name, values in [('hold',hold),('gap',gap),('flight',flight)]:
        for q in [10,25,50,75,90]:
            result[f'{name}_{q}'] = np.percentile(values,q)
        result[name+'_sd'] = np.std(values)
    return result
