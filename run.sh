#!/bin/bash

day=$1

test -z "$day" && echo "Provide day to execute, e.g. 'run.sh day8'" && exit

echo "Day $day ----------------------------------------------------------------"
cd ${day}
python -m ${day}
cd ..
