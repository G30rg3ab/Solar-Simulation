from Solar import Solar
import numpy as np

class SolarEuler(Solar):
    '''
    Class for running orbital simulation using Euler method
    '''
    def __init__(self):
        super().__init__()
        # setting the energy file name to results-euler.txt
        self.energy_file_name = 'results-euler.txt'
        for body in self.bodies:
            # setting initial acceleration of the bodies to 0
            body.a = np.array([0, 0])

            if body.name != 'sun':
                # setting the initial velocities of planets and satelite
                self.v =  np.array([0, np.sqrt(self.G * body.mass/(body.orbital_radius))])
            else:
                # setting the initial velocity of the sun
                self.v = np.array([0, 0])

    # function which we overwrite so that we can update positions and velocities using Direct Euler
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

if __name__ == '__main__':
    # creating SolarEuler object
    simulator = SolarEuler()
    # running the simulation
    simulator.run()


