## General remarks

This is a quick guide to setup PyTorch with ROCm support inside a docker container.  Assumes a .deb based system. See [ROCm install](https://rocm.github.io/ROCmInstall.html) for supported operating systems and general information on the ROCm software stack.

An install of the latest released ROCm version is recommended.

1) **Follow the instructions from ROCm installation page to install the baseline ROCm driver**<br>
https://rocmdocs.amd.com/en/latest/Installation_Guide/Installation-Guide.html

## Option1 (Recommended) : Use docker image with PyTorch pre-installed

**Pull the latest public PyTorch docker container**

This option provides a docker image which has PyTorch ROCm installed. Users can launch the docker container and train/run deep learning models directly. This docker image will run on both gfx900 (Vega10-type GPU - MI25, Vega56, Vega64,...), gfx906 (Vega20-type GPU - MI50, MI60) and gfx908 (MI100)

`docker run -it --network=host --device=/dev/kfd --device=/dev/dri --group-add video --ipc=host --shm-size 8G rocm/pytorch:latest`<br>
This will automatically download the image if it does not exist on the host. You can also pass `-v` argument to mount any data directories on to the container.

## Option 2: Install using published PyTorch ROCm docker image
2) **Obtain docker image:**<br>
`docker pull rocm/pytorch:latest-base`

3) **Clone PyTorch repository on the host:**<br>
 `cd ~`<br>
 `git clone https://github.com/pytorch/pytorch.git`<br>
 `cd pytorch`<br>
 `git submodule update --init --recursive`<br>

4) **Start a docker container using the downloaded image:**<br>
`sudo docker run -it -v $HOME:/data --privileged --rm --device=/dev/kfd --device=/dev/dri --group-add video rocm/pytorch:latest-base`<br>
Note: This will mount your host home directory on `/data` in the container.

5) **Change to previous PyTorch checkout from within the running docker:**<br>
`cd /data/pytorch`

6) **Build PyTorch for ROCm:**<br>
By default, PyTorch will build for gfx803, gfx900, gfx906 and gfx908 simultaneously (to see which AMD uarch you have, run `/opt/rocm/bin/rocm_agent_enumerator` (might need to install `rocminfo` package)). If you want to compile only for your uarch, `export PYTORCH_ROCM_ARCH=<uarch>` to gfx803, gfx900, gfx906 or gfx908. Then build with<br>
  `.jenkins/pytorch/build.sh`<br>
  This will first hipify the PyTorch sources and then compile, needing 16 GB of RAM to be available to the docker image.

7) **Confirm working installation:**<br>
   `.jenkins/pytorch/test.sh` <br>
runs all CI unit tests and skips as appropriate on your system based on ROCm and, e.g., single or multi GPU configuration. No tests will fail if the compilation and installation is correct. Additionally, this step will install torchvision which most PyTorch script use to load models. E.g., running the PyTorch examples requires torchvision. <br>
Individual test sets can be run with <br>
   `PYTORCH_TEST_WITH_ROCM=1 python test/test_nn.py --verbose`<br>
   Where `test_nn.py` can be replaced with any other test set.

8) **Commit the container to preserve the pytorch install (from the host):**<br>
   `sudo docker commit <container_id> -m 'pytorch installed'`<br>

## Option 3: Install using PyTorch upstream docker file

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
`sudo docker run -it -v $HOME:/data --privileged --rm --device=/dev/kfd --device=/dev/dri --group-add video <image_id>`<br>
Note: This will mount your host home directory on `/data` in the container.

5) **Change to previous PyTorch checkout from within the running docker:**<br>
`cd /data/pytorch`

6) **Build PyTorch for ROCm:**<br>
By default, PyTorch will build for gfx803, gfx900, gfx906 and gfx908 simultaneously (to see which AMD uarch you have, run `/opt/rocm/bin/rocm_agent_enumerator` (might need to install `rocminfo` package)). If you want to compile only for your uarch, `export PYTORCH_ROCM_ARCH=<uarch>` to gfx803, gfx900, gfx906 or gfx908. Then build with<br>
  `.jenkins/pytorch/build.sh`<br>
  This will first hipify the PyTorch sources and then compile, needing 16 GB of RAM to be available to the docker image.

7) **Confirm working installation:**<br>
   `.jenkins/pytorch/test.sh` <br>
runs all CI unit tests and skips as appropriate on your system based on ROCm and, e.g., single or multi GPU configuration. No tests will fail if the compilation and installation is correct. Additionally, this step will install torchvision whih most PyTorch script use to load models. E.g., running the pytorch examples requires torchvision. <br>
Individual test sets can be run with <br>
   `PYTORCH_TEST_WITH_ROCM=1 python test/test_nn.py --verbose`<br>
   Where `test_nn.py` can be replaced with any other test set.

8) **Commit the container to preserve the pytorch install (from the host):**<br>
   `sudo docker commit <container_id> -m 'pytorch installed'`<br>


## Try PyTorch examples
1) **Clone the PyTorch examples repository:**<br>
   `git clone https://github.com/pytorch/examples.git`

2) **Run individual example: MNIST**<br>
   `cd examples/mnist`<br>
   Follow instructions in `README.md`, in this case:<br>
   `pip install -r requirements.txt`
   `python main.py`
3) **Run individual example: Try ImageNet training** <br>
   `cd ../imagenet`<br>
   Follow instructions in `README.md`.
