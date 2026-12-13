#!/bin/bash

pushd `dirname $0`

tests=$(echo *-test.py)

for test in $tests
do
  echo "Test $test ----------------------------------------------------------------"
  #cd ${test}
  python $test
  #cd ..
done

popd
