#!/bin/bash
days=`seq 1 2`

pushd `dirname $0`

for day in $days
do
  echo "Day $day ----------------------------------------------------------------"
  cd day${day}
  python -m day${day}-test
  cd ..
done

popd
