## General Remarks
This is a quick guide to setup Caffe2 with ROCm support inside docker container and run on AMD GPUs. Caffe2 with ROCm support offers complete functionality on a single GPU achieving great performance on AMD GPUs using both native ROCm libraries and custom hip kernels. This requires your host system to have rocm-1.9.2 drivers installed. Please refer to [ROCm install](https://github.com/RadeonOpenCompute/ROCm/blob/master/README.md) to install ROCm software stack. If your host system doesn't have docker installed, please refer to [docker install](https://docs.docker.com/install/linux/docker-ce/ubuntu/#install-docker-ce). It is recommended to add the user to the docker group to avoid root permission to run docker, please refer [here](https://docs.docker.com/install/linux/linux-postinstall/).

This guide provides two options to run Caffe2.
1. Launch the docker container using a docker image with Caffe2 installed.
2. Build Caffe2 from source inside a Caffe2 ROCm docker image.

## Option 1: Docker image with Caffe2 installed
This option provides a docker image which has Caffe2 installed. Users can launch the docker container and train/run deep learning models directly. This docker image will run on both gfx900(Vega10-type GPU - MI25, Vega56, Vega64,...) and gfx906(Vega20-type GPU - MI50, MI60)
1) **Launch the docker container**<br>
`docker run -it --network=host --device=/dev/kfd --device=/dev/dri --group-add video rocm/caffe2:230-wrabbit-v2`<br>
This will automatically download the image if it does not exist on the host. You can also pass `-v` argument to mount any data directories on to the container.

## Option 2: Install using Caffe2 ROCm docker image.
1) **Clone PyTorch repository on the host:**<br>
 `cd ~`<br>
 `git clone --recurse-submodules https://github.com/pytorch/pytorch.git`<br>
 `cd pytorch`<br>
 `git submodule update --init --recursive`<br>
2) **Launch the docker container**<br>
`docker run -it --network=host --device=/dev/kfd --device=/dev/dri --group-add video -v $PWD:/pytorch rocm/caffe2:unbuilt-230-wrabbit-v2`<br>
Navigate to pytorch directory `cd /pytorch` inside the container.
3) **Build Caffe2 from source**<br>
If running on gfx900/vega10-type GPU(MI25, Vega56, Vega64,...)<br>
`.jenkins/caffe2/build.sh`<br>
If running on gfx906/vega20-type GPU(MI50, MI60)<br>
`HCC_AMDGPU_TARGET=gfx906 .jenkins/caffe2/build.sh`<br>

## Test the Caffe2 Installation
To validate Caffe2 installation, for both options, run 
1) **Test Command**<br>
`cd build_caffe2 && python -c 'from caffe2.python import core' 2>/dev/null && echo "Success" || echo "Failure"`<br>
If the test fails, make sure the following environment variables are set.
`LD_LIBRARY_PATH=/pytorch/build_caffe2/lib`<br>
`PYTHONPATH=/pytorch/build_caffe2`<br>
2) **Running unit tests in Caffe2**<br>
`.jenkins/caffe2/test.sh`<br>

## Run benchmarks
Caffe2 benchmarking script supports the following networks *MLP, AlexNet, OverFeat, VGGA, Inception, Resnet50*

To run benchmarks for networks MLP, AlexNet, OverFeat, VGGA, Inception run the command from pytorch home directory replacing `<name_of_the_netwrok>` with one of the networks. 

`python build_caffe2/caffe2/python/convnet_benchmarks.py --batch_size 32 --model <name_of_the_network> --engine MIOPEN`<br>

## Running example scripts
Please refer to the example scripts in `caffe2/python/examples`. It currently has `resnet50_trainer.py` which can run resnets, ResNeXt's with various layer, groups, depth configurations and `char_rnn.py` which uses RNNs to do character level prediction.  

## Building own docker images
After cloning the pytorch repository, you can build your own Caffe2 ROCm docker image. Navigate to pytorch repo and run<br>
`cd docker/caffe2/jenkins`<br>
`./build.sh py2-clang7-rocmdeb-ubuntu16.04`<br>
This should complete with a message "Successfully built <image_id>" which can then be used to install Caffe2 as in Option 2 above.