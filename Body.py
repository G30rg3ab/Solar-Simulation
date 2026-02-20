import numpy as np
import math
from numpy.linalg import norm
from Angle import Angle

class Body(object):
    '''
    Class which represents a celestial body
    '''
    def __init__(self, name, mass, orbit_radius, colour, animation_radius):
        '''
        Initialisation function for Body object

        Parameters
        ----------
        name: str
            name of the body.

        mass: float
            mass of the body in solar mass.

        orbit_radius: float
            orbit radius of the body in AU.

        colour: str
            disply colour of the body in animation.

        animation_raduis: float
            radius of body shown on the animation in Au.
        '''

        self.name = name
        # mass in kg
        self.mass = mass
        # orbital radius in m
        self.orbital_radius = orbit_radius
        # colour - need to strip trailing line return!
        self.colour = colour.strip()
        # get the animation radius
        self.animation_radius = animation_radius
        # set the year to 0
        self.year = 0
        # get time in earth years since last complete orbit
        self.time_of_last_orbit = 0
        # store the angle of the planet (measured from +ve y axis clockwise)
        self.angle = Angle(np.pi/2)
        # create list to store orbital periods
        self.orbital_periods = []

    def initialise(self, G, p):
        '''
        Function which sets starting parameters for the velocity, acceleration and position

        Parameters
        ----------
        G: float
            gravitaional constant

        p: Body
            body which we want to compare position relative to
        '''

        # initial position, initial coords = (orbit, radius, 0)
        self.r = np.array([self.orbital_radius, 0])

        # initial velocity, tangential to position
        # speed = sqrt(G * mass/r)
        if (self.orbital_radius == 0.0):
            self.v = np.array([0, 0])
        else:
            v_y = math.sqrt(G*p.mass/self.orbital_radius)
            self.v = np.array([0, v_y])

        #initial acceleration, using gravitational force law
        if (self.orbital_radius == 0.0):
            self.a = np.array([0, 0])
        else:
            self.a = self.updateAcc(G, p)
        # set acc_old = acc to start Veeman
        self.a_old = self.a

    def updatePos(self, G, dt):
        '''
        Function that updates position of body using Beeman numerical integration method.

        Parameters
        ----------
        G: float
            gravitational constant in (AU^3 M⊙^-1 yr^-2)

        dt: float
            timestep in earth years
        '''
        # keep old position to check for year
        self.r_old = self.r
        
        # update position first using Beeman
        self.r = self.r + self.v * dt + (4*self.a - self.a_old)*dt*dt/6.0

        # update angle
        ang = np.arctan2(self.r[0], self.r[1])
        if ang < 0:
            ang += 2*np.pi

        self.angle.updateAngle(ang)
        
    def updatePosEuler(self, dt):
        '''
        Function that updates the position of a body using Euler method.
        '''
        # keep old position to check for year
        self.r_old = self.r

        self.r = self.r + self.v * dt

    def updateVelEuler(self, G, dt, p):
        '''
        Function that updates the velocity of a body using Euler method.
        '''
        a_new = self.updateAcc(G, p)
        self.v = self.v + a_new * dt

    def updateVel(self, G, dt, p):
        '''
        Function that updates the velocity of a body usning Beeman numerical integration method.

        Parameters
        ----------
        G: float
            gravitational constant in (AU^3 M⊙^-1 yr^-2)

        dt: float
            timestep in earth years
        '''
        # update velocity second using Beeman
        a_new = self.updateAcc(G, p)
        self.v = self.v + (2*a_new + 5*self.a - self.a_old)*dt/6.0

        # now update acceleration ready for the next iteration
        self.a_old = self.a
        self.a = a_new

    def updateAcc(self, G, p):
        '''
        Function that updates acceleration if a body

        Parameters
        ----------
        G: float
            gravitational constant in (AU^3 M⊙^-1 yr^-2)
        '''
        # update acc (gravitational force law)
        pos = self.r - p.r
        a = -G*p.mass*pos/math.pow(norm(pos), 3)
        return a

    def newYear(self):
        '''
        Function which increments year by one if there is a new year.
        
        Returns
        -------
        rtype: bool
            returns True if there is a new year otherwise false.
        '''
        # update when the planet passes the +x axis
        if (self.r_old[1] < 0.0 and self.r[1] > 0.0):
            self.year += 1
            return True
        else:
            return False

    def kineticEnergy(self):
        '''
        Function which determines the kinetic energy for the body.

        Returns
        -------
        rtype: float
            returns the kinetic energy for the body in Mo AU^2 earth year^-2
        '''
        # calculating the kinetic energy ke = 1/2 m v.v
        ke = np.dot(self.v, self.v)*self.mass/2

        # returning kinetic energy for body in Mo AU^2 earth year^-2
        return ke



