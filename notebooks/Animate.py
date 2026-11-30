from IPython.display import HTML, Markdown, clear_output
import numpy as np
import matplotlib
import matplotlib.pyplot as pyplot
from matplotlib import cm as colourmap
from mpl_toolkits.mplot3d import Axes3D
import matplotlib.animation as animation
from sage.all import var

t = var('t')
x = var('x')

class IllegalArgumentError(ValueError):
    pass

class SubplotAnimation1D(animation.TimedAnimation):
    
    def __init__(self,f,kwargs: dict):

        if not isinstance(f, list):
            self.f = [f]
        else:
            self.f = f
        
        arg_list = [*kwargs]
        
        if('x_range' in arg_list):
            self.x0 = kwargs['x_range'][0]
            self.x1 = kwargs['x_range'][1]
        else:
            self.x0 = 0
            self.x1 = np.pi + 0.01
            
        if( 'y_range' in arg_list ):
            self.y0,self.y1 = kwargs['y_range']
        else:
            self.y0,self.y1 = (1.0,1.0)
            
        if('t_range' in arg_list):
            self.t0 = kwargs['t_range'][0]
            self.tf = kwargs['t_range'][1]
        else:
            raise IllegalArgumentError()
            
        if('nframes' in arg_list):
            self.nframes = kwargs['nframes']
        else:
            self.nframes=20

        self.v_line = kwargs.get('v_line')
        self.title = kwargs.get('title')
        self.grid = kwargs.get('grid')
        self.samples = kwargs.get('samples',100)
        self.var = kwargs.get('t_var',t)
        
        self.ts = self.t0
        self.te = self.tf
        
        figure = pyplot.figure(10)
            
        self.canvas = figure.canvas
        self.axes = figure.add_subplot(1,1,1)
        
        # Vectorize function v to use with np arrays
        #self.f = np.vectorize(f,otypes=[float])
        
        # Compute values for the time integration
        self.tvals = np.array([(self.ts+i*(self.te-self.ts)/self.nframes) for i in range(0,self.nframes+1)],dtype='float64')
        
        # Init a blank figure
        self.init_vals=np.array([[0]])
        self.artist1 = self.axes.plot(self.init_vals,self.init_vals)
        self.axes.set_ylim([self.y0, self.y1])
        
        # Computing the grid
        self.x_values = np.linspace(self.x0,self.x1,self.samples,dtype=float)
        
        animation.TimedAnimation.__init__(self, figure, interval=100, blit=True,repeat=True)

        pyplot.close(figure);
        

    def _draw_frame(self, framedata):
        i = framedata
        
        self.axes.clear()
        ti = self.tvals[i]

        for f in self.f:
            
            g = f.subs({self.var : ti}).simplify()
            g = np.vectorize(g,otypes=[float])
            u_values = g(self.x_values)

            self.artist1 = self.axes.plot(self.x_values,u_values)
        
        if self.v_line is not None:
            self.axes.vlines(self.v_line,self.y0,self.y1,colors='black',lw=2)
        self.axes.set_ylim([self.y0, self.y1])
        
        # Add title to plot
        if self.title:
            self.axes.set_title(f'$t$ = {ti:1.5f}')

        if self.grid:
            self.axes.grid(True)

    def new_frame_seq(self):
        return iter(range(self.tvals.size))

    def _init_draw(self):
        artist = [self.artist1]
        
def movie1D(f,**kwargs):
            
    ani = SubplotAnimation1D(f,kwargs)
    clear_output()
    display(Markdown('**The animation is being rendered, please be patient...**'))
    ani_jshtml = ani.to_jshtml()
    ani_html = HTML(ani_jshtml)
    clear_output()
    display(ani_html)
    display(Markdown('**You can slow down the animation (if you want) by using the - button.**'))
    
    pass
