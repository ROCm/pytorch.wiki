### General remarks

This is a quick guide to setup PyTorch with ROCm support inside a docker container.  Assumes a .deb based system. See [ROCm install](https://rocm.github.io/ROCmInstall.html) for supported operating systems and general information on the ROCm software stack.

A ROCm install version 2.9 is required currently.

1) **Install or update rock-dkms on the host system:**<br>
`sudo apt-get install rock-dkms`<br>
or<br>
`sudo apt-get update`<br>
`sudo apt-get upgrade`<br>

### Recommended: Install using published PyTorch ROCm docker image

2) **Obtain docker image:**<br>
`docker pull rocm/pytorch:rocm2.9_ubuntu18.04_py3.6` or
`docker pull rocm/pytorch:rocm2.9_ubuntu16.04_py3.6_pytorch`

3) **Clone PyTorch repository on the host:**<br>
 `cd ~`<br>
 `git clone https://github.com/pytorch/pytorch.git`<br>
 `cd pytorch`<br>
 `git submodule update --init --recursive`<br>

4) **Start a docker container using the downloaded image:**<br>
`sudo docker run -it -v $HOME:/data --privileged --rm --device=/dev/kfd --device=/dev/dri --group-add video rocm/pytorch:rocm2.9_ubuntu18.04_py3.6`<br>
Note: This will mount your host home directory on `/data` in the container.

5) **Change to previous PyTorch checkout from within the running docker:**<br>
`cd /data/pytorch`

6) **Build PyTorch for ROCm:**<br>
By default, PyTorch will build for gfx803, gfx900, and gfx906 simultaneously (to see which AMD uarch you have, run `/opt/rocm/bin/rocm_agent_enumerator`, gfx900 are Vega10-type GPUs (MI25, Vega56, Vega64, ...) and work best). If you want to compile only for your uarch, `export PYTORCH_ROCM_ARCH=gfx900` to gfx803, gfx900, or gfx906. Then build with<br>
  `.jenkins/pytorch/build.sh`<br>
  This will first hipify the PyTorch sources and then compile using 4 concurrent jobs, needing 16 GB of RAM to be available to the docker image.

7) **Confirm working installation:**<br>
   `.jenkins/pytorch/test.sh` <br>
runs all CI unit tests and skips as appropriate on your system based on ROCm and, e.g., single or multi GPU configuration. No tests will fail if the compilation and installation is correct. Additionally, this step will install torchvision which most PyTorch script use to load models. E.g., running the PyTorch examples requires torchvision. <br>
Individual test sets can be run with <br>
   `PYTORCH_TEST_WITH_ROCM=1 python test/test_nn.py --verbose`<br>
   Where `test_nn.py` can be replaced with any other test set.

8) **Commit the container to preserve the pytorch install (from the host):**<br>
   `sudo docker commit <container_id> -m 'pytorch installed'`<br>

### Option 2: Install using PyTorch upstream docker file

2) **Clone PyTorch repository on the host:**<br>
 `cd ~`<br>
 `git clone https://github.com/pytorch/pytorch.git`<br>
 `cd pytorch`<br>
 `git submodule update --init --recursive`<br>

3) **Build PyTorch docker image:**<br>
`cd pytorch/docker/caffe2/jenkins`<br>
`./build.sh py3.6-clang7-rocmdeb-ubuntu18.04`<br>
This should complete with a message "Successfully built <image_id>"<br>
Note here that other software versions may be chosen, such setups are currently not tested though!

4) **Start a docker container using the new image:**<br>
`sudo docker run -it -v $HOME:/data --privileged --rm --device=/dev/kfd --device=/dev/dri --group-add video <image_id>`<br>
Note: This will mount your host home directory on `/data` in the container.

5) **Change to previous PyTorch checkout from within the running docker:**<br>
`cd /data/pytorch`

6) **Build PyTorch for ROCm:**<br>
By default, PyTorch will build for gfx803, gfx900, and gfx906 simultaneously (to see which AMD uarch you have, run `/opt/rocm/bin/rocm_agent_enumerator`, gfx900 are Vega10-type GPUs (MI25, Vega56, Vega64, ...) and work best). If you want to compile only for your uarch, `export PYTORCH_ROCM_ARCH=gfx900` to gfx803, gfx900, or gfx906. Then build with<br>  `.jenkins/pytorch/build.sh`<br>
  This will first hipify the PyTorch sources and then compile using 4 concurrent jobs, needing 16 GB of RAM to be available to the docker image.

7) **Confirm working installation:**<br>
   `.jenkins/pytorch/test.sh` <br>
runs all CI unit tests and skips as appropriate on your system based on ROCm and, e.g., single or multi GPU configuration. No tests will fail if the compilation and installation is correct. Additionally, this step will install torchvision whih most PyTorch script use to load models. E.g., running the pytorch examples requires torchvision. <br>
Individual test sets can be run with <br>
   `PYTORCH_TEST_WITH_ROCM=1 python test/test_nn.py --verbose`<br>
   Where `test_nn.py` can be replaced with any other test set.

8) **Commit the container to preserve the pytorch install (from the host):**<br>
   `sudo docker commit <container_id> -m 'pytorch installed'`<br>

### Option 3: Install using minimal ROCm docker file

2) **Download pytorch dockerfile:**<br>
[Dockerfile](Dockerfile)

3) **Build docker image:**<br>
`cd pytorch_docker`<br>
`sudo docker build .`<br>
This should complete with a message "Successfully built <image_id>"

4) **Start a docker container using the new image**:<br>
`sudo docker run -it -v $HOME:/data --privileged --rm --device=/dev/kfd --device=/dev/dri --group-add video <image_id>`<br>
Note: This will mount your host home directory on `/data` in the container.

5) **Clone pytorch master (on to the host)**:<br>
   `cd ~`<br>
   `git clone https://github.com/pytorch/pytorch.git` or `git clone https://github.com/ROCmSoftwarePlatform/pytorch.git`<br>
   `cd pytorch`<br>
   `git submodule update --init --recursive`<br>

6) **Run "hipify" to prepare source code (in the container)**:<br>
   `cd /data/pytorch/`<br>
   `python tools/amd_build/build_amd.py`<br>

7) **Build and install pytorch:**<br>
   By default, PyTorch will build for gfx803, gfx900, and gfx906 simultaneously (to see which AMD uarch you have, run `/opt/rocm/bin/rocm_agent_enumerator`, gfx900 are Vega10-type GPUs (MI25, Vega56, Vega64, ...) and work best). If you want to compile only for your uarch, `export PYTORCH_ROCM_ARCH=gfx900` to gfx803, gfx900, or gfx906. Then build with<br>
   `USE_MKLDNN=0 USE_ROCM=1 MAX_JOBS=4 python setup.py install --user`<br>
    Use`MAX_JOBS=n` to limit peak memory usage.  If building fails try falling back to fewer jobs. 4 jobs assume available 
    main memory of 16 GB or larger.

8) **Confirm working installation:**<br>
   `.jenkins/pytorch/test.sh` <br>
runs all CI unit tests and skips as appropriate on your system based on ROCm and, e.g., single or multi GPU configuration. No tests will fail if the compilation and installation is correct. Additionally, this step will install torchvision whih most PyTorch script use to load models. E.g., running the pytorch examples requires torchvision. <br>
Individual test sets can be run with <br>
   `PYTORCH_TEST_WITH_ROCM=1 python test/test_nn.py --verbose`<br>
   Where `test_nn.py` can be replaced with any other test set.

9) **Commit the container to preserve the pytorch install (from the host):**<br>
   `sudo docker commit <container_id> -m 'pytorch installed'`<br>

### Option 4: Install directly on host
This is an option for advanced users that can analyze and solve potential problems arising from their environment and/or dependencies. This assumes a `python2.7` based install, `python3.6` will work but pip dependencies may be different.

Note: We've received a report that as of ROCm 2.6, the host system must have gcc newer than version 6, same report indicates version 8 works.

1) **Install ROCm and ROCm dependencies on host**<br>
   Follow instructions in [ROCm install documentation](https://rocm.github.io/ROCmInstall.html). In particular, the following packages must be installed:<br>
  `rock-dkms rocm-dev rocm-libs miopen-hip hipsparse rocthrust hipcub rccl roctracer-dev`

2) **Install PyTorch package requirements:**<br>
   Using the package manager of your distribution (`apt` or `yum`) install `git python-pip libopenblas-dev cmake libnuma-dev autoconf build-essential ca-certificates curl libgoogle-glog-dev libhiredis-dev libiomp-dev libleveldb-dev liblmdb-dev libopencv-dev  libpthread-stubs0-dev libsnappy-dev sudo vim libprotobuf-dev protobuf-compiler`.<br>
   Package names are for Ubuntu 16.04, other distributions may have different naming.

3) **Install PyTorch pip requirements:**<br>
   `pip install enum34 numpy pyyaml setuptools typing cffi future hypothesis`

4) **Adjust ROCm internal dependency declarations:**<br>
   This is a current shortcoming that we will address in a future ROCm release. Please be aware that this alters your ROCm installation!<br>
   `sed -i 's/find_dependency(hip)/find_dependency(HIP)/g' /opt/rocm/rocsparse/lib/cmake/rocsparse/rocsparse-config.cmake`<br>
    `sed -i 's/find_dependency(hip)/find_dependency(HIP)/g' /opt/rocm/rocfft/lib/cmake/rocfft/rocfft-config.cmake`<br>
    `sed -i 's/find_dependency(hip)/find_dependency(HIP)/g' /opt/rocm/miopen/lib/cmake/miopen/miopen-config.cmake`<br>
    `sed -i 's/find_dependency(hip)/find_dependency(HIP)/g' /opt/rocm/rocblas/lib/cmake/rocblas/rocblas-config.cmake`<br>
    `sed -i 's/find_dependency(hip)/find_dependency(HIP)/g' /opt/rocm/rccl/lib/cmake/rccl/rccl-config.cmake`<br>
    `sed -i 's/find_dependency(hip)/find_dependency(HIP)/g' /opt/rocm/hipsparse/lib/cmake/hipsparse/hipsparse-config.cmake`<br>

5) **Clone pytorch master:**<br>
   `cd ~`<br>
   `git clone https://github.com/pytorch/pytorch.git` or `git clone https://github.com/ROCmSoftwarePlatform/pytorch.git`<br>
   `cd pytorch`<br>
   `git submodule update --init --recursive`<br>

6) **Run "hipify" to prepare source code**:<br>
   `cd /data/pytorch/`<br>
   `python tools/amd_build/build_amd.py`<br>

7) **Build and install pytorch:**<br>
   By default, PyTorch will build for gfx803, gfx900, and gfx906 simultaneously (to see which AMD uarch you have, run `/opt/rocm/bin/rocm_agent_enumerator`, gfx900 are Vega10-type GPUs (MI25, Vega56, Vega64, ...) and work best). If you want to compile only for your uarch, `export PYTORCH_ROCM_ARCH=gfx900` to gfx803, gfx900, or gfx906. Then build with<br>
   `USE_ROCM=1 USE_LMDB=1 USE_OPENCV=1 MAX_JOBS=4 python setup.py install --user`<br>
    Use`MAX_JOBS=n` to limit peak memory usage.  If building fails try falling back to fewer jobs. 4 jobs assume available 
    main memory of 16 GB or larger.

8) **Confirm working installation:**<br>
   `PYTORCH_TEST_WITH_ROCM=1 python test/run_test.py --verbose`<br>
runs all unit tests and skips as appropriate on your system based on ROCm and, e.g., single or multi GPU configuration. No tests will fail if the compilation and installation is correct.<br>
Individual test sets can be run with <br>
   `PYTORCH_TEST_WITH_ROCM=1 python test/test_nn.py --verbose`<br>
   Where `test_nn.py` can be replaced with any other test set.

### Try PyTorch examples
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
