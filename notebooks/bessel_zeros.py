import numpy as np
from scipy.special import jn_zeros as besselJ_zeros
from scipy.special import yn_zeros as besselY_zeros

class BesselJ_zeros:
    
    '''Compute the first 5 roots for the BesselJ functions with order 0-4 using a simple heuristic.
       Note that the 0th root ($m = 0$) doesn't exist and so it is left empty for clarity.
       So, the first root is the second element of the array for that order (BesselJ_zeros.get(order, 1))
       Notice that for the other orders we defined the 'zeroth' zero as 0 since the value 
       of BeeselJ at 0 would be zero  '''
    
    
    def __init__(self,max_order=4,num_zeros=4):
        
        self.zeros=[]
        
        for order in range(0,max_order+1):
            
            roots = besselJ_zeros(order,num_zeros)
            
            root_list = np.insert(0.0,[1],roots)

            self.zeros.append(root_list)

        
    def get(self,order,num_zero):
        
        if order==0 and num_zero==0:
            raise ValueError("The root provided is invalid for the corresponding order.")
        else:
            return self.zeros[order][num_zero]

class BesselY_zeros:
    
    '''Compute the first 5 roots for the BesselJ functions with order 0-4 using a simple heuristic.
       Note that the 0th root ($m = 0$) doesn't exist and so it is left empty for clarity.
       So, the first root is the second element of the array for that order (BesselY_zeros.get(order, 1))'''    
    
    
    def __init__(self,max_order=4,num_zeros=4):
        
        self.zeros=[]
        
        for order in range(0,max_order+1):
            
            root_list = [None]
                
            r = find_root(bessel_Y(order,x),0.1,3+order)
            
            root_list.append(r)
            
            for root in range(2,num_zeros+1):
                
                r = find_root(bessel_Y(order,x),r+0.1,r+4+order*0.2)
                root_list.append(r)
                
            self.zeros.append(root_list)

        
    def get(self,order,num_zero):
        
        if num_zero==0:
            raise ValueError("The root provided is invalid.")
        else:
            return self.zeros[order][num_zero]