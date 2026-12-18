import xarray as xr
import numpy as np
import ast

def configure():
    global run_id
    run_id             = '/scratch/project_2012773/twelves/pika-ergom-boundary/test_iterj'
    global bgc_input_file
    bgc_input_file     = 'init/init_LL12_2020.nc'
    global oce_phys_file
    oce_phys_file    = '/scratch/project_2012773/twelves/forcing/gof_bnd_iterj.nc'
    global wind_file
    wind_file          = '/scratch/project_2012773/twelves/forcing/gof_winds_iterj.nc'
    global solar_file
    solar_file         = '/scratch/project_2012773/twelves/forcing/gof_shortwave_iterj.nc'
    # minimum kmax
    global kmax_min
    kmax_min           = 15                   # Specify minimum number of vertical levels
    global initial_datetime
    initial_datetime   = np.datetime64("2020-01-01")
    global final_datetime
    final_datetime     = np.datetime64("2021-01-01")
    global start_date    
    start_date         = (initial_datetime - np.datetime64("1899-12-31")).astype(int)
    start_date         = ast.literal_eval(str(start_date))
    global end_date
    end_date           = (final_datetime   - np.datetime64("1899-12-31")).astype(int)
    end_date           = ast.literal_eval(str(end_date))
    global repeated_runs
    repeated_runs      = 1                    # how often the same forcing period is repeated
    global timestep
    timestep           = 1.0/24               # timestep [days]
    global output_interval
    output_interval    = 24.0/24              # output interval [days]
    
    # read in coordinates
    ds = xr.open_dataset(oce_phys_file)

    global location_longitude
    location_longitude = ds.longitude.values.item()                 # longitude [deg], for zenith angle calculation
    global location_latitude
    location_latitude  = ds.latitude.values.item()                # latitude  [deg], for zenith angle calculation
    
    ###-------

    global location_altitude
    location_altitude  = 0.0                  # altitude [m], for zenith angle calculation
    global density_water
    density_water      = 1035.0               # Density of water [kg/m3] to convert between mol/kg and mol/m3
    global num_vmove_steps
    num_vmove_steps    = 1                    # if >1, this splits the vertical movement timestep (keep CFL criterion valid if tracers move very fast)
    global num_vdiff_steps
    num_vdiff_steps    = 10                   # if >1, this splits the vertical mixing (keep CFL criterion valid if tracers move very fast)
    global min_diffusivity
    min_diffusivity    = 1e-4                 # minimum vertical turbulent diffusivity [m2/s]
    global max_diffusivity
    max_diffusivity    = 1                    # maximum vertical turbulent diffusivity [m2/s]

    ### ~~~ pika-ERGOM ~~~ 
    
    global release_dates                      # List of dates at which to release Lagrangian particles from phytoplankton bloom
    release_dates = [(dt.date(2020,7,15) - dt.date(1899,12,31)).days,
                     (dt.date(2020,9,1)  - dt.date(1899,12,31)).days]
