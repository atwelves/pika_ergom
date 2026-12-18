#!/bin/bash
#SBATCH --job-name=pika-ergom
#SBATCH --account=project_2012773
#SBATCH --time=03:00:00
#SBATCH --mem-per-cpu=1G
#SBATCH -o stdout.log
#SBATCH -e stderr.log
#SBATCH --ntasks=1
#SBATCH --nodes=1

module load python-geo

# loop over length of boundary 

for j in $(seq 0 70);
do

	sed -i "s/iterj/$j/" configure.py

	python run.py

	# restore default values
	sed -i "s/test_$j/test_iterj/" configure.py
        sed -i "s/gof_bnd_$j/gof_bnd_iterj/" configure.py
	sed -i "s/gof_winds_$j/gof_winds_iterj/" configure.py
	sed -i "s/gof_shortwave_$j/gof_shortwave_iterj/" configure.py

done
