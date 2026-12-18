# ~~~~~~~~~~~~~~~~ pika-ERGOM ~~~~~~~~~~~~~~~ #

# --- Why pika-ERGOM? --- #

Running a coupled hydrodynamic-biogeochemical model typically takes many times longer than running the hydrodynamics alone; hence several days or weeks of computer time are required for each model iteration.  In addition, biogeochemical models tyically contain a large number of poorly-constrained parameters.  A standalone (water-column) biogeochemical model such as **pika-ERGOM** can be used to understand biogeochemical processes and build intuition, but also to narrow down the parameter-space to be explored with the full 3D coupled model.  On an ordinary laptop, **pika-ERGOM** simulates one year (at a timestep of one hour) within less than a minute.   

# --- What is in this repository? --- #

This repository contains a modified version of the standalone Python-based application of the Ecological ReGional Ocean Model ERGOM.  The original Python code (and code templates) can be found at https://git.iow.de/ERGOM/Templates/src/branch/kpar-cdom/1d_python.  So far (10.07.2026) only the code itself has been edited at FMI, and thus the code templates are out of date and shouldn't be used.

Inside the _code_ directory there are two further sub-directories, _init_ and _physics_, providing initial biogeochemical conditions and physical forcing respectively.  The textfiles contained within were obtained from Hagen Radtke at the Leibniz Institute for Baltic Sea Research (IOW), and were used for initial testing.  Subsequently, the initial conditions and forcing have been updated at FMI as detailed below.  Each branch comes with default settings, but the model system can in principle be applied at any location where inputs for temperature, salinity, mixed layer depth, wind and solar radiation can be obtained.

# --- What is in this branch? --- #

This branch, **Hiiumaa* cannot be run out-the-box, but instead includes a script *prepare_transect.py*, which extracts the necessary fields for a series of locations along a transect.  Atmospheric forcing is extracted from the ERA5 reanalysis, whilst ocean variables -- temperature, salinity and mixed layer depth -- are extracted from the BALMFC reanalysis.  The run is configured for the year 2020, and takes January initial conditions from the station LL15, close to Hiiumaa at the southern end of the transect.  A minimum number of vertical levels is imposed, to insure that all points along the transect are deep enough for a summertime thermocline to form.  Where the bathymetry is too shallow, temperature and salinity fields are filled down to this minimum depth.

# --- What is ERGOM? --- #

The Ecological ReGional Ocean Model (ERGOM, https://ergom.net/) was developed at IOW in order to model biogeochemical cycles in the Baltic Sea.  It has most often been used online coupled to the Modular Ocean Model (MOM), but has also been coupled to various other hydrodynamic models, including via the Framework for Aquatic Biogeochemical Models (FABM, https://github.com/fabm-model/fabm).  As part of the Baltic Sea Monitoring Forecasting Centre (BALMFC, https://marine.copernicus.eu/about/producers/bal-mfc), ERGOM is coupled, via FABM to the Nucleus for European Modelling of the Ocean (NEMO, https://forge.nemo-ocean.eu/nemo).  NEMO-Ergom is also being developed further (https://github.com/atwelves/ERGOM) for application to the Gulf of Finland as part of the Coastal Waters under Pressure (CoWup, project https://cowup.fmi.fi/).

ERGOM is not in general distributed as a traditional code base.  Instead the ERGOM model is designed to be generated from two distinct components.  The first is a set of textfiles that describe the biogeochemical processes; the second is a template (or set of templates) that dictate how these processes should be written for compatibility with a given programming language and hydrodynamic model.  For standalone versions of ERGOM such as this one, where physical constraints are imposed as forcing without coupling to a hydrodynamic model, the template(s) simply translate the text files into the intended language - in this case, Python.

# --- What has changed with pika-ERGOM? --- #

The original Python implementation of ERGOM simulated a single year using textfiles as inputs and forcing.  In **pika-ERGOM** the code has been updated so that it can also read and write netCDF files.  In the original standalone version of ERGOM, diffusivity is read off from a text file as forcing.  In **pika-ERGOM**, diffusivity is instead calculated on-the-fly at each timestep from the wind speed and mixed layer inputs, using the vertical diffusivity calculator built for the Lagrangian modelling framework OpenDrift (https://github.com/OpenDrift/opendrift/tree/master/opendrift/models).  By default, **pika-ERGOM** uses the Large et al. (1994) parameterization of vertical diffusivity (https://doi.org/10.1029/94RG01872).

Some phytoplankton growth parameters have been tuned, as indicated in the cgt_init_constants file, and a new parameterization for sinking speed has been added.  Instead of sinking at a constant rate, detrtitus now slows down when it reaches the thermocline, with the maximum sinking velocity w_max adjusted by a term depending on the gradient of temperature with depth, dT/dZ:

w = w_max (1 - (dt/dZ)/(K_sink + dt/dZ))

with the inclusion of a new constant K_sink, currently set to 0.5 K/m.

# --- Instructions for basic use --- #

Once you have cloned this repository, no further preparation steps are needed to make your first **pika-ERGOM** run.  Simply go to the code directory and execute

**python run.py**

and the model will run an iteration with the run_id "_ctrl_"

This generates netcdf files as outputs.  To plot stuff quickly, go to the file code/comp_cmems.py and choose the parameters

run_id =                                                                                      [] # names of pika-ergom iterations     
                                                                                           
dpt    =                                                                                      [] # depth

units  =                                                                                      [] # units

var    =                                                                                      [] # variable
                                                                                                  
ds    = xr.open_dataset('init/cmems_station_Utö_bgc_2020.nc').sel(depth=dpt,method='nearest').[] # variable
       
Make sure the variable name matches on both lines!

And then 

**python comp_cmems.py**

will generate time series comparing pika-ergom with the BALMFC Biogeochemistry reanalysis for the given variable and depth.

**python plot_phyto,py**

will generate time series for the three phytoplankton groups (diatoms, dinoflagellates, cyanobacteria)

To make a new pika-ergom run with different parameter choices:

1) Make a new run_id in the configure.py file 
2) Edit parameter values in cgt_init_constants.py
3) Add your new run_id to the array in the comp_cmems.py file
4) Re-run and re-plot

# --- For more advanced use --- #

- **submit_ensemble.sh** can be used to run an ensemble of simulations with different parameters in cgt_init_constants.py

- **run_with_particle_release** can be used to follow Lagrangian trajectories of particles released in the bloom (detritus) 
