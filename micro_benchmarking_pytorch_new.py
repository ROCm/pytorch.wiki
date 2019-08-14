import torch
import torchvision
import random
import time
import argparse
import os
import sys
import math
import torch.nn as nn
from fp16util import network_to_half, get_param_copy
from shufflenet import shufflenet
from shufflenet_v2 import shufflenet as shufflenet_v2

def weight_init(m):
    if isinstance(m, nn.Conv2d):
        n = m.kernel_size[0] * m.kernel_size[1] * m.out_channels
        m.weight.data.normal_(0, math.sqrt(2. / n))
        if m.bias is not None:
            m.bias.data.zero_()
    elif isinstance(m, nn.BatchNorm2d):
        m.weight.data.fill_(1)
        m.bias.data.zero_()
#'shufflenet_v2_x0_5', 'shufflenet_v2_x1_0', 'shufflenet_v2_x1_5', 'shufflenet_v2_x2_0', 'shufflenetv2'
def get_network(net):
    if (net == "alexnet"):
        return torchvision.models.alexnet().to(device="cuda")
    elif (net == "densenet121"):
        return torchvision.models.densenet121().to(device="cuda")
    elif (net == "densenet161"):
        return torchvision.models.densenet161().to(device="cuda")
    elif (net == "densenet169"):
        return torchvision.models.densenet169().to(device="cuda")
    elif (net == "densenet201"):
        return torchvision.models.densenet201().to(device="cuda")
    elif (net == "googlenet"):
        return torchvision.models.googlenet().to(device="cuda")
    elif (net == "inception"):
        return torchvision.models.inception(aux_logits=False).to(device="cuda")
    elif (net == "inception_v3"):
        return torchvision.models.inception_v3(aux_logits=False).to(device="cuda")
    elif (net == "mobilenet_v2"):
        return torchvision.models.mobilenet_v2().to(device="cuda")
    elif (net == "resnet18"):
        return torchvision.models.resnet18().to(device="cuda")
    elif (net == "resnet34"):
        return torchvision.models.resnet34().to(device="cuda")
    elif (net == "resnet50"):
        return torchvision.models.resnet50().to(device="cuda")
    elif (net == "resnet101"):
        return torchvision.models.resnet101().to(device="cuda")
    elif (net == "resnet152"):
        return torchvision.models.resnet152().to(device="cuda")
    elif (net == "resnext50"):
        return torchvision.models.resnext50_32x4d().to(device="cuda")
    elif (net == "resnext101"):
        return torchvision.models.resnext101_32x8d().to(device="cuda")
    elif (net == "shufflenet"):
        model = shufflenet().to(device="cuda")
        model.apply(weight_init)
        return model
    elif (net == "shufflenet_v2_x05"):
        return torchvision.models.shufflenet_v2_x0_5().to(device="cuda")
    elif (net == "shufflenet_v2_x10"):
        return torchvision.models.shufflenet_v2_x1_0().to(device="cuda")
    elif (net == "shufflenet_v2_x15"):
        return torchvision.models.shufflenet_v2_x1_5().to(device="cuda")	
    elif (net == "SqueezeNet"):
        return torchvision.models.squeezenet1_0().to(device="cuda")
    elif (net == "SqueezeNet1.1"):
        return torchvision.models.squeezenet1_1().to(device="cuda")
    elif (net == "vgg11"):
        return torchvision.models.vgg11().to(device="cuda")
    elif (net == "vgg13"):
        return torchvision.models.vgg13().to(device="cuda")
    elif (net == "vgg16"):
        return torchvision.models.vgg16().to(device="cuda")
    elif (net == "vgg19"):
        return torchvision.models.vgg19().to(device="cuda")
    elif (net == "vgg11_bn"):
        return torchvision.models.vgg11_bn().to(device="cuda")
    elif (net == "vgg13_bn"):
        return torchvision.models.vgg13_bn().to(device="cuda")
    elif (net == "vgg16_bn"):
        return torchvision.models.vgg16_bn().to(device="cuda")
    elif (net == "vgg19_bn"):
        return torchvision.models.vgg19_bn().to(device="cuda")
    # segmentation models
    elif (net == "deeplabv3_resnet50"):
        return torchvision.models.segmentation.deeplabv3_resnet50().to(device="cuda")
    elif (net == "deeplabv3_resnet101"):
        return torchvision.models.segmentation.deeplabv3_resnet101().to(device="cuda")
    elif (net == "fcn_resnet50"):
        return torchvision.models.segmentation.deeplabv3_resnet50().to(device="cuda")
    elif (net == "fcn_resnet101"):
        return torchvision.models.segmentation.deeplabv3_resnet101().to(device="cuda")
    else:
        print ("ERROR: not a supported model.")
        sys.exit(1)

def forwardbackward(inp, optimizer, network, target):
    optimizer.zero_grad()
    out = network(inp)
    # WIP: googlenet, deeplabv3_*, fcn_* missing log_softmax for this to work
    loss = torch.nn.functional.cross_entropy(out, target)
    loss.backward()
    optimizer.step()

def run_benchmarking(net, batch_size, iterations, run_fp16, dataparallel, device_ids):
    network = get_network(net)
    if (run_fp16):
        network = network_to_half(network)
    if (dataparallel):
      if (device_ids):
        network = torch.nn.DataParallel(network, device_ids=device_ids)
      else:
        network = torch.nn.DataParallel(network)
    if (net == "inception_v3"):
        inp = torch.randn(batch_size, 3, 299, 299, device="cuda")
    else:
        inp = torch.randn(batch_size, 3, 224, 224, device="cuda")
    if (run_fp16):
        inp = inp.half()
    target = torch.arange(batch_size, device="cuda")
    param_copy = network.parameters()
    if (run_fp16):
        param_copy = get_param_copy(network)
    optimizer = torch.optim.SGD(param_copy, lr = 0.01, momentum = 0.9)

    ## warmup.
    print ("INFO: running forward and backward for warmup.")
    forwardbackward(inp, optimizer, network, target)
    forwardbackward(inp, optimizer, network, target)

    time.sleep(1)
    torch.cuda.synchronize()

    ## benchmark.
    print ("INFO: running the benchmark..")
    tm = time.time()
    for i in range(iterations):
        forwardbackward(inp, optimizer, network, target)
    torch.cuda.synchronize()
    
    tm2 = time.time()
    time_per_batch = (tm2 - tm) / iterations

    print ("OK: finished running benchmark..")
    print ("--------------------SUMMARY--------------------------")
    print ("Microbenchmark for network : {}".format(net))
    print ("Mini batch size [img] : {}".format(batch_size))
    print ("Time per mini-batch : {}".format(time_per_batch))
    print ("Throughput [img/sec] : {}".format(batch_size/time_per_batch))

def main():
    net = args.network
    batch_size = args.batch_size
    iterations = args.iterations
    run_fp16 = args.fp16
    dataparallel = args.dataparallel
    device_ids_str = args.device_ids
    if (args.device_ids):
        device_ids = [int(x) for x in device_ids_str.split(",")]
    else:
        device_ids = None

    run_benchmarking(net, batch_size, iterations, run_fp16, dataparallel, device_ids)

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument("--network", type=str, 
        choices=['alexnet', 'vgg11', 'vgg13', 'vgg16', 'vgg19', 'vgg11_bn', 'vgg13_bn', 'vgg16_bn', 'vgg19_bn', 'resnet18', 'resnet34', 'resnet50', 'resnet101', 'resnet152', 'shufflenet', 'shufflenet_v2_x05', 'shufflenet_v2_x10', 'shufflenet_v2_x15', 'SqueezeNet', 'SqueezeNet1.1', 'densenet121', 'densenet169', 'densenet201', 'densenet161', 'inception', 'inception_v3', 'resnext50', 'resnext101', 'mobilenet_v2', 'googlenet' , 'deeplabv3_resnet50', 'deeplabv3_resnet101', 'fcn_resnet50', 'fcn_resnet101' ],
        required=True, help="Network to run.")
    parser.add_argument("--batch-size" , type=int, required=False, default=64, help="Batch size")
    parser.add_argument("--iterations", type=int, required=False, default=20, help="Iterations")
    parser.add_argument("--fp16", type=int, required=False, default=0,help="FP16 mixed precision benchmarking")
    parser.add_argument("--dataparallel", action='store_true', required=False, help="Use torch.nn.DataParallel api to run on multiple devices")
    parser.add_argument("--device_ids", type=str, required=False, default=None, help="Comma-separated list (no spaces) to specify which devices (0-indexed) to run dataparallel api on")

    args = parser.parse_args()

    main()
