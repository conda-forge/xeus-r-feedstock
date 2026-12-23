#!/bin/bash

set -eux

# Only needed when building with r-base <=4.5.3 which depends on binutils_linux
# through gxx_linux. The activation script of binutils_linux causes these errors:
# cc1: error: unknown value 'nocona' for '-march'
# cc1: error: unknown value 'haswell' for '-mtune'
unset CFLAGS
unset CXXFLAGS
unset CPPFLAGS

# r-base depends on make, which is therefore installed in the host environment.
# When cross-compiling, cmake picks up the version of make installed in the host
# environment to compile the test program.
if [[ "${build_platform}" != "${target_platform}" ]]; then
    CMAKE_ARGS="${CMAKE_ARGS} -DCMAKE_MAKE_PROGRAM=${BUILD_PREFIX}/bin/make"
fi

mkdir build && cd build

cmake ${CMAKE_ARGS} \
      -DCMAKE_BUILD_TYPE=Release      \
      -DBUILD_TESTING=OFF             \
      -DXEUS_R_BUILD_STATIC=OFF       \
      -DCMAKE_INSTALL_PREFIX=$PREFIX  \
      -DCMAKE_PREFIX_PATH=$PREFIX     \
      -DCMAKE_INSTALL_LIBDIR=lib      \
      $SRC_DIR

make install
