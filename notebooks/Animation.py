from IPython.display import HTML, Markdown, clear_output
import numpy as np
import matplotlib
import matplotlib.pyplot as pyplot
from matplotlib import cm as colourmap
from mpl_toolkits.mplot3d import Axes3D
import matplotlib.animation as animation


class SubplotAnimation(animation.TimedAnimation):
    
    def __init__(self,v,m,n,c,t0,tf,kwargs: dict):
        
        self.m = m
        self.n = n
        self.c = c
        
        arg_list = [*kwargs]
        
        if('x_range' in arg_list):
            self.x0 = kwargs['x_range'][0]
            self.x1 = kwargs['x_range'][1]
        else:
            self.x0 = 0
            self.x1 = np.pi + 0.01
            
        if('y_range' in arg_list):
            self.y0 = kwargs['y_range'][0]
            self.y1 = kwargs['y_range'][1]
        else:
            self.y0 = self.x0
            self.y1 = self.x1
            
        if('zrange' in arg_list):
            self.zrange = kwargs['zrange']
        else:
            self.zrange = None
            
        if('nframes' in arg_list):
            self.nframes = kwargs['nframes']
        else:
            self.nframes=20
            
        if('polar' in arg_list):
            
            self.polar = kwargs['polar']
            
            if('r' not in arg_list):
                raise Exception("When using Polar coordinates you must specify r.")
            else:
                self.a = kwargs['r']

            self.r0 = 0
            self.r1 = self.a
            
            if( 'p_range' in arg_list):
                self.p0 = kwargs['p_range'][0]
                self.p1 = kwargs['p_range'][1]
            else:
                self.p0 = 0
                self.p1 = 2*np.pi
                
        else:
            self.polar=False
            
        if('surface_plot' in arg_list):
            self.surface=True
        else:
            self.surface=False
            
        if('implicit_plot' in arg_list):
            self.implicit=True
        else: 
            self.implicit=False
        
        self.ts = t0
        self.te = tf
        
        figure = pyplot.figure(4)
        
        if self.surface == True :
            self.axes = figure.add_subplot(projection='3d')
        
        else:
            self.axes = figure.add_subplot(1,1,1)
            
        self.canvas = figure.canvas
        
        # Vectorize function v to use with np arrays
        self.v = np.vectorize(v,otypes=[float])
        
        # Compute values for the time integration
        self.tvals = np.array([(self.ts+i*(self.te-self.ts)/self.nframes) for i in range(0,self.nframes+1)],dtype='float64')
        
        # Init a blank figure
        self.init_vals=np.array([[0,0],[0,0]])
        
        if self.surface == True:

            # Computing the grid
            if self.polar == True:
                self.r_values = np.linspace(self.r0, self.r1, num=50, dtype=float)
                self.p_values = np.linspace(self.p0, self.p1, num=50,dtype=float)
                self.r_values, self.p_values = np.meshgrid(self.r_values,self.p_values)
                self.x_values, self.y_values = self.r_values*np.cos(self.p_values), self.r_values*np.sin(self.p_values)

            else:
                self.x_values = np.arange(self.x0, self.x1, 0.1,dtype=float)
                self.y_values = np.arange(self.y0, self.y1, 0.1,dtype=float)
                self.x_values, self.y_values = np.meshgrid(self.x_values,self.y_values)

            # Plot
            self.artist1 = self.axes.plot_surface(self.init_vals,self.init_vals,self.init_vals)
            
        else:
            
            # Computing the grid
            self.x_values = np.linspace(self.x0,self.x1, retstep = 0.1,dtype=float)
        
        animation.TimedAnimation.__init__(self, figure, interval=100, blit=True,repeat=True)

        pyplot.close(figure);
        

    def _draw_frame(self, framedata):
        i = framedata
        
        self.axes.clear()
        ti = self.tvals[i]
        if self.surface == True:        
            
            # Set the range for the vertical axes
            self.axes.set(zlim3d=self.zrange, zlabel='z')           
            # Evaluate the function v
            if self.polar == True :
                #z = self.v(self.r_values,self.p_values,ti)
                z = self.v(self.r_values,self.p_values,ti,self.m,self.n,self.c)
            else:
#                z = self.v(self.x_values,self.y_values,ti)
                z = self.v(self.x_values,self.y_values,ti,self.m,self.n,self.c)
                self.axes.set_xlim(self.x0,self.x1)
                self.axes.set_ylim(self.y0,self.y1)            
            # Plot
            self.artist1 = self.axes.plot_surface(self.x_values, self.y_values, \
                                                  z, cmap = colourmap.coolwarm, \
                                                  linewidth=0, antialiased=False,animated=True)
        
        else:
            y = self.v(self.x_values,ti)
            self.artist1 = self.axes.plot(self.x_values,y)
        
        # Add title to plot
        self.axes.set_title(f'$t$ = {ti:1.2f}')

    def new_frame_seq(self):
        return iter(range(self.tvals.size))

    def _init_draw(self):
        artist = [self.artist1]
        
def movie(v,m,n,c=1,t0=0,tf=1,**kwargs):
            
    ani = SubplotAnimation(v,m,n,c,t0,tf,kwargs)
    clear_output()
    display(Markdown('# The animation is being rendered, please be patient...'))
    ani_jshtml = ani.to_jshtml()
    ani_html = HTML(ani_jshtml)
    clear_output()
    display(ani_html)
    display(Markdown('# You can slow down the animation (if you want) by using the - button.'))
    
    pass