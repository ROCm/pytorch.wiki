## General Remarks
This is a quick guide to setup Caffe2 with ROCm support inside docker container and run on AMD GPUs. Caffe2 with ROCm support offers complete functionality on a single GPU achieving great performance on AMD GPUs using both native ROCm libraries and custom hip kernels. This requires your host system to have rocm-2.1 drivers installed. Please refer to [ROCm install](https://github.com/RadeonOpenCompute/ROCm/blob/master/README.md#installing-from-amd-rocm-repositories) to install ROCm software stack. If your host system doesn't have docker installed, please refer to [docker install](https://docs.docker.com/install/linux/docker-ce/ubuntu/#install-docker-ce). It is recommended to add the user to the docker group to run docker as a non-root user, please refer [here](https://docs.docker.com/install/linux/linux-postinstall/).

This guide provides two options to run Caffe2.
1. Launch the docker container using a docker image with Caffe2 installed.
2. Build Caffe2 from source inside a Caffe2 ROCm docker image.

## Option 1: Docker image with Caffe2 installed
This option provides a docker image which has Caffe2 installed. Users can launch the docker container and train/run deep learning models directly. This docker image will run on both gfx900(Vega10-type GPU - MI25, Vega56, Vega64,...) and gfx906(Vega20-type GPU - MI50, MI60)
1) **Launch the docker container**<br>
For gfx900 devices(Vega10-type GPU - MI25, Vega56, Vega64,...)<br>
`docker run -it --network=host --device=/dev/kfd --device=/dev/dri --group-add video rocm/pytorch:rocm2.1_ubuntu16.04_py2.7_caffe2_gfx900`<br>
For gfx906 devices(Vega20-type GPU - MI50, MI60)<br>
`docker run -it --network=host --device=/dev/kfd --device=/dev/dri --group-add video rocm/pytorch:rocm2.1_ubuntu16.04_py2.7_caffe2_gfx906`<br>
This will automatically download the image if it does not exist on the host. You can also pass `-v` argument to mount any data directories on to the container.

## Option 2: Install using Caffe2 ROCm docker image.
1) **Clone PyTorch repository on the host:**<br>
 `cd ~`<br>
 `git clone --recurse-submodules https://github.com/pytorch/pytorch.git`<br>
 `cd pytorch`<br>
 `git submodule update --init --recursive`<br>
2) **Launch the docker container**<br>
`docker pull rocm/pytorch:rocm2.1_ubuntu16.04`<br>
`docker run -it --network=host --device=/dev/kfd --device=/dev/dri --group-add video -v $PWD:/pytorch rocm/pytorch:rocm2.1_ubuntu16.04`<br>
3) **Build Caffe2 from source**<br>
`cd /pytorch`<br>
`.jenkins/caffe2/build.sh`<br>

## Test the Caffe2 Installation
To validate Caffe2 installation, run 
1) **Test Command**<br>
`cd ~ && python -c 'from caffe2.python import core' 2>/dev/null && echo "Success" || echo "Failure"`<br>

2) **Running unit tests in Caffe2**<br>
`cd /pytorch`<br>
`.jenkins/caffe2/test.sh`<br>

## Run benchmarks
Caffe2 benchmarking script supports the following networks *MLP, AlexNet, OverFeat, VGGA, Inception*

To run benchmarks for networks MLP, AlexNet, OverFeat, VGGA, Inception run the command from pytorch home directory replacing `<name_of_the_network>` with one of the networks. 

`python caffe2/python/convnet_benchmarks.py --batch_size 64 --model <name_of_the_network> --engine MIOPEN`<br>

## Running example scripts
Please refer to the example scripts in `caffe2/python/examples`. It currently has `resnet50_trainer.py` which can run ResNet's, ResNeXt's with various layer, groups, depth configurations and `char_rnn.py` which uses RNNs to do character level prediction.  

## Building own docker images
After cloning the pytorch repository, you can build your own Caffe2 ROCm docker image. Navigate to pytorch repo and run<br>
`cd docker/caffe2/jenkins`<br>
`./build.sh py2-clang7-rocmdeb-ubuntu16.04`<br>
This should complete with a message "Successfully built <image_id>" which can then be used to install Caffe2 as in Option 2 above.