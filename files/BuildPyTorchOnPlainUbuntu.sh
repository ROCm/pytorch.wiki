#!/bin/sh

#Required variables: adjust variable values according to the environments
export UBUNTU_VERSION=20.04
export ROCM_VERSION=5.2
export ANACONDA_PYTHON_VERSION=3.7
export BUILD_ENVIRONMENT=pytorch-linux-focal-rocm5.2-py3.7

#Optional variables
# AMD GPU targets
export PYTORCH_ROCM_ARCH=gfx906
# (optional) Install protobuf for ONNX
PROTOBUF=yes
# (optional) Install database packages like LMDB and LevelDB
DB=yes
# (optional) Install vision packages like OpenCV and ffmpeg
VISION=yes
# (optional) Install a specific clang version
#export CLANG_VERSION=
# (optional) Install a specific gcc version
#export GCC_VERSION=


# Git Installation
apt update && apt -y install git

#Git clone Pytorch from a branch
git clone --recursive <PyTorch repo path> -b <branch name>

export DEBIAN_FRONTEND=noninteractive

#Navigate to docker directory
cd pytorch/.circleci/docker

#Modify install_conda.sh file
sed -i 's/chown jenkins/#chown jenkins/g' ./common/install_conda.sh
sed -i 's/as_jenkins / /g' ./common/install_conda.sh

# Install common dependencies (so that this step can be cached separately)
cp ./common/install_base.sh install_base.sh
bash ./install_base.sh
rm install_base.sh

# Install clang
cp ./common/install_clang.sh install_clang.sh
bash ./install_clang.sh
rm install_clang.sh

# Install conda and other packages (e.g., numpy, pytest)
export PATH=/opt/conda/bin:$PATH
mkdir -p /opt/conda
cp requirements-ci.txt /opt/conda/requirements-ci.txt
cp ./common/install_conda.sh install_conda.sh
bash ./install_conda.sh
rm install_conda.sh && rm /opt/conda/requirements-ci.txt

# Install gcc
cp ./common/install_gcc.sh install_gcc.sh
bash ./install_gcc.sh
rm install_gcc.sh

# (optional) Install protobuf for ONNX
cp ./common/install_protobuf.sh install_protobuf.sh
if [ -n "${PROTOBUF}" ]
then bash ./install_protobuf.sh
fi
rm install_protobuf.sh
export INSTALLED_PROTOBUF=${PROTOBUF}

# (optional) Install database packages like LMDB and LevelDB
cp ./common/install_db.sh install_db.sh
if [ -n "${DB}" ]
then bash ./install_db.sh
fi
rm install_db.sh
export INSTALLED_DB=${DB}

# (optional) Install vision packages like OpenCV and ffmpeg
cp ./common/install_vision.sh install_vision.sh
if [ -n "${VISION}" ]
then bash ./install_vision.sh
fi
rm install_vision.sh
export INSTALLED_VISION=${VISION}

# Install rocm
# NOTE: Check if the AMDGPU mapping exists for your ROCm version in install_rocm.sh.
# If not, please refer to ROCm installation instructions on https://docs.amd.com/ to 
# determine AMDGPU version corresponding to your ROCm version and add it to the 
# AMDGPU_VERSIONS map in install_rocm.sh.
cp ./common/install_rocm.sh install_rocm.sh
bash ./install_rocm.sh
rm install_rocm.sh
export PATH=/opt/rocm/bin:$PATH
export PATH=/opt/rocm/hcc/bin:$PATH
export PATH=/opt/rocm/hip/bin:$PATH
export PATH=/opt/rocm/opencl/bin:$PATH
export PATH=/opt/rocm/llvm/bin:$PATH
export MAGMA_HOME=/opt/rocm/magma
export LANG=C.UTF-8
export LC_ALL=C.UTF-8

# Install ccache/sccache (do this last, so we get priority in PATH)
cp ./common/install_cache.sh install_cache.sh
export PATH=/opt/cache/bin:$PATH
bash ./install_cache.sh
rm install_cache.sh

# Build PyTorch
cd /pytorch/
bash .jenkins/pytorch/build.sh
