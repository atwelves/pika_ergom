import xarray as xr
import numpy as np

# name of boundary file
bnd_file = '/projappl/project_2012773/balmfc_reanalysis/physics/phys_bnd_2020.nc'
ds       = xr.open_dataset(bnd_file)
# number of points along boundary
nj       = len(ds.latitude.values)

atm_file = '/projappl/project_2012773/share/forcing/era5_nbal/era5_nbal_y2020*' # add location of input atmospheric files here

# directory for storage of temporary files
temp_dir = '/scratch/project_2012773/twelves/forcing'

for j in range (0,nj):
    # select point along boundary
    dsj = ds.isel(latitude=j)
    dsj.to_netcdf('{}/gof_bnd_{}.nc'.format(temp_dir,j))
    print(dsj)
	
    # read coordinates
    lat = dsj.latitude.values
    lon = dsj.longitude.values
    print(lat)
        
    df = xr.open_mfdataset(atm_file)
    df = df.sel(latitude=lat,method='nearest').sel(longitude=lon,method='nearest')
    
    # write shortwave file
    df.msdwswrf.to_netcdf('{}/gof_shortwave_{}.nc'.format(temp_dir,j))

    u_wind = df.u10
    v_wind = df.v10
    wind_speed = np.sqrt(np.square(u_wind)+np.square(v_wind))
    
    # write wind file
    wind_speed.to_netcdf('{}/gof_winds_{}.nc'.format(temp_dir,j))
