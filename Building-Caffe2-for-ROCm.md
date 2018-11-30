# General Remarks
This is a quick guide to setup Caffe2 with ROCm support inside docker container and run on AMD GPUs. Caffe2 with ROCm support offers complete functionality on a single GPU achieving great performance on AMD GPUs using both native ROCm libraries and custom hip kernels. This requires your host system to have rocm-1.9.2 drivers installed. Please refer to [ROCm install](https://github.com/RadeonOpenCompute/ROCm/blob/master/README.md) to install ROCm software stack. If your host system doesn't have docker installed, please refer to [docker install](https://docs.docker.com/install/linux/docker-ce/ubuntu/#install-docker-ce). It is recommended to add the user to the docker group to avoid root permission to run docker, please refer [here](https://docs.docker.com/install/linux/linux-postinstall/).

This guide provides two options to run Caffe2.
1. Launch the docker container using a docker image with Caffe2 installed.
2. Build Caffe2 from source inside a Caffe2 ROCm docker image.

# Option 1: Docker image with Caffe2 installed
This option provides a docker image which has Caffe2 installed. Users can launch the docker container and train/run deep learning models directly. This docker image will run on both gfx900(Vega10-type GPU - MI25, Vega56, Vega64,...) and gfx906(Vega20-type GPU - MI50, MI60)
1) **Launch the docker container**<br>
`docker run -it --network=host --device=/dev/kfd --device=/dev/dri --group-add video rocm/caffe2:230-wrabbit-v2`
This will automatically download the image if it does not exist on the host. You can also pass `-v` argument to mount any data directories on to the container.

# Option 2: Install using Caffe2 ROCm docker image.
1) **Clone PyTorch repository on the host:**<br>
 `cd ~`<br>
 `git clone https://github.com/pytorch/pytorch.git`<br>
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

#Test the Caffe2 Installation
To validate Caffe2 installation, for both options, run 
1) `cd build_caffe2 && python -c 'from caffe2.python import core' 2>/dev/null && echo "Success" || echo "Failure"`<br>
If the test fails, make sure the following environment variables are set.
`LD_LIBRARY_PATH=/pytorch/build_caffe2/lib`<br>
`PYTHONPATH=/pytorch/build_caffe2`<br>
2) **Running unit tests in Caffe2**<br>
`.jenkins/caffe2/test.sh`<br>

# Run benchmarks
Navigate to build directory, `cd /pytorch/build_caffe2` to run benchmarks.
Caffe2 benchmarking script supports the following networks.
1. MLP
2. AlexNet
3. OverFeat
4. VGGA
5. Inception
6. Inception_v2
7. Resnet50 

*Special case:* Inception_v2 will need model protobuf files to run the benchmarks. Protobufs can be downloaded from caffe2 model zoo using the below command.
`python caffe2/python/models/download.py inception_v2`<br>
This will download the protobufs to current working directory.

To run benchmarks for networks MLP, AlexNet, OverFeat, VGGA, Inception, Resnet50 run the command replacing `<name_of_the_netwrok>` with one of the networks. 

`python caffe2/python/convnet_benchmarks.py --batch_size 32 --model <name_of_the_network> --engine MIOPEN`<br>

To run Inception_v2, please add additional argument `--model_path` to the above command which should point to the model directories downloaded above.

`python caffe2/python/convnet_benchmarks.py --batch_size 32 --model <name_of_the_network> --engine MIOPEN  --model_path <path_to_model_protobufs>`<br>
