
from Body import Body
import matplotlib.pyplot as plt
import matplotlib.patches
from matplotlib.animation import FuncAnimation
matplotlib.use('TKAgg')
import math
import scipy
import numpy as np
from itertools import combinations
from numpy.linalg import norm
from TextFile import TextFile
from Angle import Angle

class Solar(object):
    '''
    Class for running orbital simulation using Beeman method
    '''
    def __init__(self):
        # name of the energy file we want to write to
        self.energy_file_name = 'results.txt'

        # getting the data from parameters file
        parametersFile = TextFile('parameters-solar.txt')
        input_data = parametersFile.toList()

        # simulation parameters
        self.niter = int(input_data[0])
        self.dt = float(input_data[1])
        self.G = float(input_data[2])
        self.launch_satelite = int(input_data[3])

        # define a variable to hold wheather the satelite has reached mars
        if self.launch_satelite:
            self.reachedMars = False
            self.back_to_earth = False

        # launch satelite parameters
        self.angle = float(input_data[-1])
        self.lv = float(input_data[-2])

        # creating an empty list of bodies
        self.bodies = []

        # iterate and initialise all of the bodies
        for i in range(4, len(input_data) -2, 5):
            name = str(input_data[i])

            # get mass from list 
            mass = float(input_data[i + 1]) 

            # get orbital radius from list
            orbital_radius = float(input_data[i + 2]) 

            # getting animation radius in AU
            anination_radius = float(input_data[i + 4]) 

            colour = str(input_data[i + 3])

            # initialise a body
            body = Body(name, mass, orbital_radius, colour, anination_radius)

            # append the body to the list of bodies
            self.bodies.append(body)

        if not self.launch_satelite:
            self.bodies = self.bodies[:-1]

        # set initial positions and velocities relative to the sun
        # sun must be first element in bodies list
        for i in range(0, len(self.bodies)):
            self.bodies[i].initialise(self.G, self.bodies[0])

        # defining a variable to hold closest distance between mars and satelite
        if self.launch_satelite:
            self.closest_distance = self.__distance(self.bodies[-1].r, self.bodies[4].r)
            self.closest_time = 0


    def init(self):
        '''
        Function which initialises animator
        '''
        # initialiser for animator
        return self.patches

    def __iterate_one_step(self):
        # update positions
        for j in range(0, len(self.bodies)):
            self.bodies[j].updatePos(self.G, self.dt)
            if self.bodies[j].name == 'satelite':
                self.patches[j].xy = self.bodies[j].r
            else:
                self.patches[j].center = self.bodies[j].r

        # then update velocities
        for j in range(0, len(self.bodies)):
            for k in range(0, len(self.bodies)):
                if (j!=k):
                    self.bodies[j].updateVel(self.G, self.dt, self.bodies[k])

    def alignment(self):
        '''
        Function that checks if the planets have aligned

        Parameters
        ----------
        None

        Returns
        -------
        rtype: bool
            true if the planets are aligned otherwise false
        '''
        # creating a list of the bodies without the sun
        planets = self.bodies[1:]
        # removing the satelite
        if self.launch_satelite:
            planets = planets[:-1]

        for i in range(0, len(planets)):
            for j in range(0, len(planets)):
                if i!=j:
                    diff = Angle.angleDifference(planets[i].angle, planets[j].angle).value
                    if diff > 20*np.pi/180:
                        return False
        return True
  
    
    def animate(self, i):
        # keep track of time in earth years
        self.time = (i + 1)*self.dt

        # get distance between mars and satelite
        if self.launch_satelite:
            distance = self.__distance(self.bodies[-1].r, self.bodies[4].r)
            if distance < self.closest_distance:
                # update distance if new distance is closer
                self.closest_distance = distance
                self.closest_time = self.time
            # check if planet has reached mars
            if distance < 0.01002688068:
                self.reachedMars = True

            if self.reachedMars:
                # get distance between satelite and earth
                satelite_earth_distance = self.__distance(self.bodies[-1].r, self.bodies[3].r)
                # check if satelute returned to earth
                if satelite_earth_distance < 0.01002688068:
                    self.back_to_earth = True



        # checking if planets are aligned
        if self.alignment():
            print('All the planets are aligned')
            self.alignmentFile.fileAppend(f'planetery alignment at {self.time}')
        
        # iterate one time step
        self.__iterate_one_step()
        
        # check to see if there is a new year for any of the bodies
        for body in self.bodies:
            if body.newYear():
                # calculating period
                orbital_period = self.time - body.time_of_last_orbit
                
                # updating the time of the last orbit
                body.time_of_last_orbit = self.time

                # apending orbital period to a list containing all orbital periods
                body.orbital_periods.append(orbital_period)

                # writing orbital period to file
                orbital_period_file = open('orbital-periods.txt', 'a')
                orbital_period_file.write(f'{body.name}, {orbital_period} \n')
                orbital_period_file.close()
                
                # printing info
                print('-'*75)
                print('New Year')
                print(f'Year: {body.year} = {self.time} Earth yrs')
                print(f'Body: {body.name}')
                print(f'Orbital Period: {orbital_period}')
                print('-'*75 + '\n')

        # need to convert from earth masses AU^2 yr^-2 to kg m^2 s-2 (J)
        # 1 earth mass = 5.97219e24 kg
        # 1 AU = 1.496e+11 m
        c = (5.97219e+24*1.496e+11*1.496e+11)/(3.154e+7*3.154e+7)
        energy = self.calcTotalEnergy()*c
       
        # writing total energy to text file
        self.energyFile.fileAppend(str(energy))

        return self.patches
    
    def calcTotalEnergy(self):
        '''
        Function that calculates the total energy of the system 

        Returns
        -------
        rtype: float
            retuns total energy of system in earth masses AU^2 earth year^-2
        '''

        # calculating total kinetic energy of system in Joules
        total_kinetic = np.sum([body.kineticEnergy() for body in self.bodies])

        # finding all combinations of two bodies
        b_combinations = combinations(self.bodies, 2)

        # calculating total potential energy of system in Mo AU^2 earth year^-2
        potential = - self.G * np.sum([(b1.mass * b2.mass)/norm(b2.r - b1.r) for (b1, b2) in b_combinations])

        # retuning sum of kinetic and potential energy in Mo AU^2 earth year^-2
        return (total_kinetic + potential)

    
    def run(self):
        '''
        Function to run the simulation
        '''
        # initialising the total energy file
        self.energyFile = TextFile(self.energy_file_name, 'Total Energy of System')
        self.energyFile.clearFile()

        # clearing the text file holding the orbital period reults
        orbitalFile = TextFile('orbital-periods.txt', 'Orbital Periods')
        orbitalFile.clearFile()

        # initialising the text file which holds the alignments of the planets
        self.alignmentFile = TextFile('alignment.txt', 'Planet Alignments')
        self.alignmentFile.clearFile()


        # launching the satelite
        if self.launch_satelite:
            self.__launchSatelite('satelite')

        # create plot elements
        fig = plt.figure()
        ax = plt.axes()

        # create list for circles
        self.patches = []

        # finding the maximum orbital_radius
        orb_rs = []
        for body in self.bodies:
            orb_rs.append(body.orbital_radius)
        r_max = np.max(orb_rs)   

        for body in self.bodies:
            # create a triangle which represents the satelite
            if body.name == 'satelite':
                triangle = matplotlib.patches.RegularPolygon(body.r, 3, body.animation_radius, color = body.colour,
                                                            animated = True)
                # add the traingle to self.patches
                self.patches.append(triangle)
            else:
                # create circles which represents planets and sun
                self.patches.append(plt.Circle(body.r, body.animation_radius, color = body.colour,
                                           animated = True))

        # add circles and traingle to axes
        for patch in self.patches:
            ax.add_patch(patch)

        # create the animator
        anim = FuncAnimation(fig, self.animate, init_func = self.init,
                             frames = self.niter, repeat = False, interval = 1, blit = True)

        # set up the axis 
        ax.axis('scaled')
        ax.set_xlim(-1.5*r_max, 1.5*r_max)
        ax.set_ylim(-1.5*r_max, 1.5*r_max)
        ax.set_xlabel('x/AU')
        ax.set_ylabel('y/AU')

        # show the plot
        plt.show()
    
    def __launchSatelite(self, satelite_name):
        '''
        Function which adds a velocty to a satelite

        Parameters
        ---------
        satelite_name: str
            name of the satelite we want to add velocity to
        '''
        # iterating over all the bodies
        for body in self.bodies:
            # finding the satelite
            if body.name == satelite_name:
                # getting x component of velocity
                vx = self.lv * np.cos(self.angle)
                # getting y component of velocity
                vy = self.lv * np.sin(self.angle)
                # adding velocity to the satellite's
                body.v += np.array([vx, vy])

    def __distance(self, OA, OB):
        '''
        Function which finds the distance between two points 

        Parameters
        ----------
        OA: NumPy array
            2D numpy array containing coordinates for body 1

        OB: NumPy array
            2D numpy array containing coordinates for body 2

        Returns
        -------
        rtype: float
            distance between the 2 bodies
        '''
        # getting vector between two positional vecors
        AB = OB - OA
        # returning magnitude of the vector
        return np.linalg.norm(AB)

if __name__ == '__main__':
    # creating Solar object
    simulator = Solar()

    # running the simulation
    simulator.run()

    # checking is we lanched a satelite and then printing info about it if we did
    if simulator.launch_satelite:
        print(f'The closest the satelite got to mars is {simulator.closest_distance} AU')
        print(f'It reached this point in {simulator.closest_time} years')

        # checking if our satellite returned to earth and priting result
        if simulator.back_to_earth:
            print("Satelite Returned to Earth")
        else:
            print('Satelite did not return to Earth')

    # creating list which holds all planets 
    # exlcudes the sun which is the first body
    # excludes the satellite which is the last body
    planets = simulator.bodies[1:-1]
    for planet in planets:
        # checking that simulation has run long enough to calculate at least one orbital period
        if planet.orbital_periods != []:
            # finding the max orbital period
            max_orbital_period = np.max(planet.orbital_periods)
            # fining the min orbital period
            min_obirtal_period = np.min(planet.orbital_periods)
            # estimating actual value for orbital period
            orbital_period = (max_orbital_period + min_obirtal_period)/2
            # calculating uncertainty for orbital period
            uncertainty = (max_orbital_period - min_obirtal_period)/2
            # priting estimates for orbital periods with their uncertainty
            print(f"Orbital Period for {planet.name}: {orbital_period} ± {uncertainty}")
