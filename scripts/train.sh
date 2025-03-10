#!/bin/bash
# Elevator Training Script
# This script trains the PPO-based elevator optimization model

echo "Starting Elevator Training..."

# Create model weights directory if it doesn't exist
mkdir -p model_weights

# Training parameters
EPOCHS=1001
LR_RATE=0.0003
LIFT_NUM=2
BUILDING_HEIGHT=8
MAX_PEOPLE_FLOOR=8
MAX_PEOPLE_ELEVATOR=8
T_HORIZON=2048
K_EPOCH=10
MINIBATCH_SIZE=64
GAMMA=0.99
LMBDA=0.95
EPS_CLIP=0.2
CRITIC_COEF=0.5
SAVE_INTERVAL=500
PRINT_INTERVAL=20

echo "Training Configuration:"
echo "  Epochs: $EPOCHS"
echo "  Learning Rate: $LR_RATE"
echo "  Number of Elevators: $LIFT_NUM"
echo "  Building Height: $BUILDING_HEIGHT"
echo "  Max People per Floor: $MAX_PEOPLE_FLOOR"
echo "  Max People per Elevator: $MAX_PEOPLE_ELEVATOR"

# Run training
python train.py \
    --epochs $EPOCHS \
    --lr_rate $LR_RATE \
    --lift_num $LIFT_NUM \
    --building_height $BUILDING_HEIGHT \
    --max_people_in_floor $MAX_PEOPLE_FLOOR \
    --max_people_in_elevator $MAX_PEOPLE_ELEVATOR \
    --T_horizon $T_HORIZON \
    --K_epoch $K_EPOCH \
    --minibatch_size $MINIBATCH_SIZE \
    --gamma $GAMMA \
    --lmbda $LMBDA \
    --eps_clip $EPS_CLIP \
    --critic_coef $CRITIC_COEF \
    --save_interval $SAVE_INTERVAL \
    --print_interval $PRINT_INTERVAL

echo "Training completed!"
echo "Model weights saved in ./model_weights/" 