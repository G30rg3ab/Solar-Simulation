import numpy as np

class TextFile():
    '''
    Class for easy text file operations
    '''
    def __init__(self, filename, title = None):
        '''
        Initialisation function for TextFile class

        Parameters
        ----------
        filename: str
            name of file which we want to perform opperations on

        title: str
            title of the file which we want to appear 
        '''
        # setting the file name
        self.filename = filename
        
        # setting the file title
        self.title = title

    def clearFile(self):
        '''
        Function that clears all the data written to the file and re-adds title
        '''
        file = open(self.filename, 'w')
        file.write(f'{self.title} \n')
        file.close()


    def toList(self, dtype = str):
        '''
        Function that converts the file to a list ignoring all lines which are commented out 
        by '#' and ignores the title of the page

        Returns
        -------
        rtype: list
            list containing the data from the file
        '''
        # creating empty list to hold data
        data = []

        # opening the file
        filein = open(self.filename, 'r') 

        # looping over all the lines and appending data to list
        for line in filein.readlines():
            # strip any white spaces from the begining and end of the line
            line = line.strip()
            # ignore empty lines and lines starting with #
            if line != '' and not line.startswith('#'):
                # skipping title
                if not line.startswith(f'{self.title}'):
                    # add the line to the list
                    data.append(dtype(line))
        # closing the file
        filein.close()
        # return data
        return data

    def fileAppend(self, value):
        '''
        Function that appends value to a file

        Parameters
        ----------
        value: Any
            value which we want to append to the file
        '''
        file = open(self.filename, 'a')
        file.write(str(value) + '\n')
        file.close()
