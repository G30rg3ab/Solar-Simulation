## Running a Simulation Using Beeman Method
To run a simulation using Beeman integration simply type 

```shell
python3 Solar.py
```

into the terminal.

## Running a Simulation Using Euler Method
To run a simulation using Euler method 

```shell
python3 SolarEuler.py
```

## Visualising Energy Plots
To plot visualisations 

```shell
python3 EnergyPlots.py
```

and then follow the instructions to select which plot you would like to view.
**Warning** 
If you want to plot energy vs time for Beeman method, Beeman simulation should be run first using

```shell
python3 Solar.py
```

If you want to plot energy vs time for Euler method, Euler simulation should be run first using 

```shell
python3 SolarEuler.py
```

If you want to plot the comparison, both should be run first.


## Launcing a Satelite to Mars
If you want to run the simulation with a satellite being launched, set parameter under '# launch satelite' to 1. 
otherwise set the parameter to 0.

## Text Files
* Orbital Periods are wrriten to 'orbital-periods.txt'
* Parameters for simulation can be found in 'parameters-solar.txt'
* Kinetic energies for Beeman method can be found in 'results.txt'
* Kinetic energies for Euler method can be found in 'results-euler.txt'