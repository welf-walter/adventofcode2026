#!/bin/bash

pushd `dirname $0`

tests=$(echo day* opt)

for test in $tests
do
  echo "Test $test ----------------------------------------------------------------"
  cd ${test}
  python -m ${test}-test
  cd ..
done

popd
