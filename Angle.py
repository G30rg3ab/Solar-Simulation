import numpy as np
import math

class Angle():
    '''
    Class which represents an angle
    '''
    def __init__(self, value):
        '''
        Initialisation function for an angle

        Parameters
        ----------
        value: float
            value of the angle
        '''
        self.value = value

    # add two angles and return a new angle
    @classmethod
    def angleDifference(cls, angle1, angle2):
        '''
        Function that finds acute angle between two angles

        Parameters
        ----------
        angle1: Angle
            first angle
        
        angle2: Angle
            second angle

        Returns
        -------
        rtype: Angle
            difference between two angles
        '''
        # use operator % to make sure that difference is always between 0
        diff = abs(angle1.value - angle2.value) % (2 * math.pi)
        # check if diff is greater than pi and return acute angle
        arg = 2*math.pi - diff if diff > math.pi else diff
        return Angle(arg)

    def updateAngle(self, value):
        '''
        Function which updates value of the angle

        Parameters
        ----------
        value: float
            value of the angle we want to set
        '''
        self.value = value