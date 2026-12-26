import matplotlib.pyplot as plt

def format_scatter_plot(limitation):
    
    ax = plt.gca()

    
    plt.xlim(*limitation)
    plt.ylim(*limitation)

    plt.figure(figsize = (4, 4))

    
    
