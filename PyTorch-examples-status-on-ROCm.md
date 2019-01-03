[PyTorch examples](https://github.com/pytorch/examples) is a collection of example workloads. We will track their status on the ROCm platform here.

## overall
As of ROCm 1.9.2, all examples work.

## dcgan
works on imagenet data

## fast_neural_style
requires `--ipc="host"`

## imagenet
trains

## mnist
trains and converges to 98% accuracy

## mnist_hogwild
trains and converges to 99% accuracy

## regression
works nc

## reinforcement_learning
`reinforce.py`:

Solved! Running reward is now 195.004583516 and the last episode runs to 199 time steps!

`actor_critic.py`:

Solved! Running reward is now 195.021560868 and the last episode runs to 199 time steps!

## snli
trains, check result

## super_resolution
works

## time_sequence_prediction
works nc

## vae
works, check loss

## world_language_model
trains, check result