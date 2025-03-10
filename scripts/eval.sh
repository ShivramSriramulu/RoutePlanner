#!/bin/bash
# Elevator Evaluation Script
# This script tests the trained PPO-based elevator optimization model

echo "Starting Elevator Evaluation..."

# Check if model file exists
MODEL_FILE="./model_weights/model_1000"
if [ ! -f "$MODEL_FILE" ]; then
    echo "Error: Model file $MODEL_FILE not found!"
    echo "Please run training first: ./scripts/train.sh"
    exit 1
fi

# Evaluation parameters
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
LR_RATE=0.0003

echo "Evaluation Configuration:"
echo "  Model File: $MODEL_FILE"
echo "  Number of Elevators: $LIFT_NUM"
echo "  Building Height: $BUILDING_HEIGHT"
echo "  Test Mode: Enabled"

# Run evaluation
python train.py \
    --test True \
    --load_file "$MODEL_FILE" \
    --epochs 10 \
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
    --critic_coef $CRITIC_COEF

echo "Evaluation completed!" 