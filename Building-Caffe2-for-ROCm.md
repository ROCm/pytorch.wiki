## General Remarks
This is a quick guide to setup Caffe2 with ROCm support inside docker container and run on AMD GPUs. Caffe2 with ROCm support offers complete functionality on a single GPU achieving great performance on AMD GPUs using both native ROCm libraries and custom hip kernels. Please refer to [ROCm install](https://github.com/RadeonOpenCompute/ROCm/blob/master/README.md#installing-from-amd-rocm-repositories) to install ROCm software stack. If your host system doesn't have docker installed, please refer to [docker install](https://docs.docker.com/install/linux/docker-ce/ubuntu/#install-docker-ce). It is recommended to add the user to the docker group to run docker as a non-root user, please refer [here](https://docs.docker.com/install/linux/linux-postinstall/).

An install of the latest released ROCm version is recommended.

1) **Follow the instructions from ROCm installation page to install the baseline ROCm driver**<br>
https://rocmdocs.amd.com/en/latest/Installation_Guide/Installation-Guide.html

## Option 1 (Recommended) : Use docker image with Caffe2 pre-installed

2) **Pull the latest public Caffe2 docker image:**<br>
`docker pull rocm/pytorch:<tag>`

where `tag` is from one of [these docker images](https://hub.docker.com/r/rocm/pytorch/tags?page=1&ordering=last_updated&name=_caffe2).

This option provides a docker image which has Caffe2 pre-installed. Users can launch the docker container and train/run deep learning models directly. This docker image will run on both gfx900 (Vega10-type GPU - MI25, Vega56, Vega64,...), gfx906 (Vega20-type GPU - MI50, MI60) and gfx908 (MI100).

3) **Start a docker container using the downloaded image:**<br>
`sudo docker run -it --privileged --device=/dev/kfd --device=/dev/dri --group-add video --ipc=host --shm-size 8G rocm/pytorch:<tag>`<br>
This will automatically download the image if it does not exist on the host. You can also pass `-v` argument to mount any data directories on to the container.


## Option 2: Install Caffe2 using Caffe2 ROCm base docker image

2) **Obtain docker image:**<br>
`docker pull rocm/pytorch:latest-base`

3) **Clone PyTorch repository on the host:**<br>
 `cd ~`<br>
 `git clone https://github.com/pytorch/pytorch.git`<br>
 `cd pytorch`<br>
 `git submodule update --init --recursive`<br>

4) **Start a docker container using the downloaded image:**<br>
`sudo docker run -it -v $HOME:/data --privileged --device=/dev/kfd --device=/dev/dri --group-add video --ipc=host --shm-size 8G rocm/pytorch:latest-base`<br>
Note: This will mount your host home directory on `/data` in the container.

5) **Change to previous PyTorch checkout from within the running docker:**<br>
`cd /data/pytorch`

6) **Build Caffe2 for ROCm:**<br>
`.jenkins/caffe2/build.sh`<br>

## Option 3: Install Caffe2 using upstream docker file

2) **Clone PyTorch repository on the host:**<br>
 `cd ~`<br>
 `git clone https://github.com/pytorch/pytorch.git`<br>
 `cd pytorch`<br>
 `git submodule update --init --recursive`<br>

3) **Build PyTorch docker image:**<br>
`cd .circleci/docker`<br>
`./build.sh pytorch-linux-bionic-rocm<version>-py3.6` (eg. `./build.sh pytorch-linux-bionic-rocm3.10-py3.6`)<br>
This should complete with a message "Successfully built <image_id>"<br>
Note here that other software versions may be chosen, such setups are currently not tested though!

4) **Start a docker container using the new image:**<br> 
`sudo docker run -it -v $HOME:/data --privileged --device=/dev/kfd --device=/dev/dri --group-add video --ipc=host --shm-size 8G <image_id>`<br>
Note: This will mount your host home directory on `/data` in the container.

Follow steps 5-6 for Option 2 from here on.

## Test the Caffe2 Installation
To validate Caffe2 installation, run 
1) **Test Command**<br>
`cd ~ && python3 -c 'from caffe2.python import core' 2>/dev/null && echo "Success" || echo "Failure"`<br>

2) **Running unit tests in Caffe2**<br>
Run the following command from pytorch home directory:
`.jenkins/caffe2/test.sh`<br>

## Run benchmarks
Caffe2 benchmarking script supports the following networks *MLP, AlexNet, OverFeat, VGGA, Inception*

To run benchmarks for networks MLP, AlexNet, OverFeat, VGGA, Inception run the command from pytorch home directory replacing `<name_of_the_network>` with one of the networks. 

`python3 caffe2/python/convnet_benchmarks.py --batch_size 64 --model <name_of_the_network> --engine MIOPEN`<br>

## Running example scripts
Please refer to the example scripts in `caffe2/python/examples`. It currently has `resnet50_trainer.py` which can run ResNet's, ResNeXt's with various layer, groups, depth configurations and `char_rnn.py` which uses RNNs to do character level prediction.
### Example 1 - ResNet-50 training
1) **Training using synthetic data**<br> 
`python3 caffe2/python/examples/resnet50_trainer.py --train_data null --batch_size 64 --epoch_size 6400 --num_epochs 2 --num_gpus 1` 
2) **Training using imagenet:** The training script expects imagenet data to be in lmdb format for training and validation data sets whose paths needs to passed to `train_data` and `test_data` arguments respectively.<br>
`python3 caffe2/python/examples/resnet50_trainer.py --train_data <path_to_train_lmdb_dir> --test_data <path_to_val_lmdb_dir> --batch_size 64 --epoch_size 1281167 --num_epochs 91 --num_gpus 1`<br>
Please tune batch_size, epoch_size, num_epochs, num_gpus arguments according to your requirement.

### Example 2 - ResNeXt-101 training
1) **Training using synthetic data**<br> 
`python3 caffe2/python/examples/resnet50_trainer.py --resnext_num_groups 32 --resnext_width_per_group 4 --num_layers 101 --train_data null --batch_size 64 --epoch_size 6400 --num_epochs 2 --num_gpus 1` 
2) **Training using imagenet:** The training script expects imagenet data to be in lmdb format for training and validation data sets whose paths needs to passed to `train_data` and `test_data` arguments respectively.<br>
`python3 caffe2/python/examples/resnet50_trainer.py --resnext_num_groups 32 --resnext_width_per_group 4 --num_layers 101 --train_data <path_to_train_lmdb_dir> --test_data <path_to_val_lmdb_dir> --batch_size 64 --epoch_size 1281166 --num_epochs 91 --num_gpus 1`<br>
Please tune batch_size, epoch_size, num_epochs, num_gpus arguments according to your requirement.
