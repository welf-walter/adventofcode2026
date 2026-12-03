#!/bin/bash

pushd `dirname $0`

days=$(echo day*)

for day in $days
do
  echo "Day $day ----------------------------------------------------------------"
  cd ${day}
  python -m ${day}-test
  cd ..
done

popd
