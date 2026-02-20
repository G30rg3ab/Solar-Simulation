import matplotlib.pyplot as plt

import numpy as np
from TextFile import TextFile

class EnergyPlots():
    def __init__(self):

        # create initialise the text files
        beemanFile = TextFile('results.txt', "Total Energy of System")
        eulerFile = TextFile('results-euler.txt', "Total Energy of System")
        parametersFile = TextFile('parameters-solar.txt')

        # we read the data from both of the file
        self.energies_beeman = beemanFile.toList(dtype = float)
        self.energies_euler = eulerFile.toList(dtype = float)

        # get the length of the energy files so we can calculate time
        self.beeman_length = len(self.energies_beeman)
        self.euler_length = len(self.energies_euler)

        # getting input data from file
        input_data = parametersFile.toList()

        # getting dt
        self.dt = float(input_data[1])

    def plotEnergies(self, zoomout = False):
        '''
        Function that plots comparison of total energy vs time
        of Euler and Beeman methods from text files

        Parameters
        ----------  
        zoomout: bool
            if you want to plot to be zoomed in (default matplotlib bounds) set to true

        '''
        # finding which simulation ran for longer
        N =  max(self.beeman_length, self.euler_length)

        # getting the amount of time the longer simulation ran for
        time_max = N * self.dt
        
        # creating the figure and axis 
        fig, ax = plt.subplots()

        # getting x values
        xs = np.linspace(0, time_max, N)

        # plotting the graph of kinetic energies vs time
        ax.plot(xs[0: len(self.energies_beeman)], self.energies_beeman, 'k-', label = 'Beeman Method')
        ax.plot(xs[0: len(self.energies_euler)], self.energies_euler, 'b-', label = "Direct Eurler Method")

        # changing label of axis
        ax.set_xlabel('year (earth yr)')
        ax.set_ylabel('Kinetic Energy (J)')

        # labeling our plot
        ax.set_title('Line Graph Showing Total Energy vs Time')

        # checking if we want to zoom out
        if zoomout:
            ax.set_ybound([-6.266389187901893e+33 - 0.001 * 6.266389187901893e+33,
                         -6.266389187901893e+33 + 0.001 * 6.266389187901893e+33])

        # plotting legend
        plt.legend()

        # showing the plot
        plt.show()

    def plotEnergiesUsingMethod(self, zoomout = False, method = 0):
        '''
        Function that plots total energy over time using selected method

        Parameters
        ----------
        zoomout: bool
            if you want to plot to be zoomed in (default matplotlib bounds) set to true

        method: int
            0 for Direct Eurler method, 1 for Beeman method
        '''

        # finding number of evaluations for total energy
        N = self.beeman_length if method == 1 else self.euler_length
  
        # setting energies to the one we want to plot
        energies = self.energies_beeman if method == 1 else self.energies_euler

        # getting total time the simulation ran for
        time = N * self.dt

        # creating the figure and axis 
        fig, ax = plt.subplots()

        # getting x values
        xs = np.linspace(0, time, N)

        # plotting the graph of kinetic energies vs time
        ax.plot(xs, energies, 'k-')

        # changing label of axis
        ax.set_xlabel('year (earth yr)')
        ax.set_ylabel('Kinetic Energy (J)')

        # labeling our plot
        ax.set_title('Line Graph Showing Total Energy vs Time')

        if zoomout:
            ax.set_ybound([-6.266389187901893e+33 - 0.001 * 6.266389187901893e+33,
                         -6.266389187901893e+33 + 0.001 * 6.266389187901893e+33])

        # showing the plot
        plt.show()

if __name__ == '__main__':
    # initalising EnergyPlots Object
    p = EnergyPlots()
    # Printing out options for which plot we want
    print("Options for Plots")
    print('1. Beeman')
    print('2. Euler')
    print('3. Comparison')
    whichplot = int(input('Which plot would you like to see (enter number): '))

    # printing options for zoom
    print('Options for Zoom')
    print('0. Zoomed in')
    print('1. Zoomed out')
    zoom = int(input('Which zoom would you like to select (enter number): '))

    # plotting the appropriate graph
    if whichplot == 3:
        p.plotEnergies(zoom)
    else:
        p.plotEnergiesUsingMethod(zoom, whichplot)

   