### General remarks

This is a quick guide to run PyTorch with ROCm support inside a provided docker image.  Assumes a .deb based system. See [ROCm install](https://rocm.github.io/ROCmInstall.html) for supported operating systems and general information on the ROCm software stack.

A ROCm install version 1.9.2 is required currently.

A Vega10 / gfx900 generation discrete graphics card is required (Vega56, Vega64, or MI25).

The image contains hipified PyTorch source, a clone of the PyTorch examples, and has PyTorch for gfx900 installed.

1) **Install or update rocm-dev on the host system:**<br>
`sudo apt-get install rocm-dev`<br>
or<br>
`sudo apt-get update`<br>
`sudo apt-get upgrade`<br>

2) **Obtain docker image:**<br>
`docker pull rocm/pytorch:rocm1.9.2_gfx900`

4) **Start a docker container using the downloaded image:**<br>
`sudo docker run -it -v $HOME:/data --privileged --rm --device=/dev/kfd --device=/dev/dri --group-add video rocm/pytorch:rocm1.9.2_gfx900`<br>
Note: This will mount your host home directory on `/data` in the container.

5) **Confirm working setup:**<br>
   `cd ~/pytorch`
   `PYTORCH_TEST_WITH_ROCM=1 python test/run_test.py --verbose`<br>
   No tests will fail if the setup is correct and hardware is supported.

6) **Run individual example: MNIST**<br>
   `cd ~/examples/mnist`<br>
   Follow instructions in `README.md`, in this case:<br>
   `pip install -r requirements.txt`
   `python main.py`
7) **Run individual example: Try ImageNet training** <br>
   `cd ~/examples/imagenet`<br>
   Follow instructions in `README.md`.
