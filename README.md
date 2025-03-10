# Route Planner

A comprehensive multi-agent reinforcement learning system for intelligent route planning and elevator optimization. This project combines geographic routing algorithms with deep reinforcement learning to solve complex transportation and building management problems.

## Overview

This project implements two core systems: an intelligent elevator management system using PPO (Proximal Policy Optimization) reinforcement learning, and a geographic route planning system using OpenStreetMap data. The elevator system optimizes passenger flow in multi-story buildings, while the routing system provides efficient pathfinding between geographic locations.

## Features

- **Multi-Agent Elevator Optimization**: PPO-based reinforcement learning for intelligent elevator scheduling
- **Geographic Route Planning**: A* search algorithm implementation for street-level navigation
- **Interactive Map Visualization**: Real-time route display using Folium and OpenStreetMap
- **Building Environment Simulation**: Configurable multi-floor building with dynamic passenger generation
- **TensorBoard Integration**: Comprehensive training metrics and visualization
- **Modular Architecture**: Separated agent, environment, and utility components for easy extension

## Tech Stack

- **Python 3.8+**
- **Deep Learning**: PyTorch 1.13.0, TensorBoardX
- **Geographic Libraries**: OSMnx, NetworkX, Folium, Geopy
- **Data Processing**: NumPy, Pandas
- **Visualization**: Matplotlib, Plotly
- **Development**: Jupyter Notebooks, IPython

## Repository Structure

```
Route-Planner/
├── agent/                 # Reinforcement learning agent components
│   ├── agent.py          # PPO agent implementation
│   └── networks.py       # Actor-Critic neural networks
├── environment/          # Simulation environment
│   ├── Building.py       # Multi-floor building simulation
│   ├── Elevator.py       # Elevator behavior logic
│   └── Passenger.py      # Passenger management
├── assets/              # Project documentation and visualizations
├── cache/               # OSMnx cached map data
├── main.py              # Geographic route planning entry point
├── train.py             # Elevator training entry point
├── routing.py           # Route planning utilities
├── operation_manager.py # Route management operations
├── utils.py             # Utility functions
├── helpers.py           # Helper functions
├── support.py           # Support utilities
├── requirements.txt     # Python dependencies
└── project_notebook.ipynb # Jupyter notebook with A* implementation
```

## Setup

1. **Create Virtual Environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

2. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Verify Installation**:
   ```bash
   python -c "import torch, osmnx, folium; print('Setup complete!')"
   ```

## Quickstart

### Elevator Training
```bash
# Train elevator optimization model
./scripts/train.sh

# Test trained model
./scripts/eval.sh
```

### Route Planning
```bash
# Interactive route planning
./scripts/route.sh

# Quick route between two locations
./scripts/route.sh "New York, NY" "Boston, MA"

# Direct Python usage
python main.py --source "San Francisco" --destination "Los Angeles" --mode walk
```

## Data

### Elevator System
- **Building Configuration**: Configurable number of floors, elevators, and passenger capacity
- **Passenger Generation**: Stochastic passenger generation with configurable probabilities
- **State Representation**: Multi-dimensional state space including floor occupancy and elevator positions

### Geographic Routing
- **Map Data**: OpenStreetMap data automatically downloaded via OSMnx
- **Caching**: Map data cached locally for improved performance
- **API Integration**: RapidAPI for route optimization (requires API key)

## Training & Evaluation

### Elevator Training Parameters
```bash
python train.py \
  --epochs 1001 \
  --lr_rate 0.0003 \
  --lift_num 1 \
  --building_height 8 \
  --max_people_in_floor 8 \
  --max_people_in_elevator 8 \
  --T_horizon 2048 \
  --K_epoch 10 \
  --minibatch_size 64 \
  --gamma 0.99 \
  --eps_clip 0.2
```

### Training Monitoring
```bash
# View training progress with TensorBoard
tensorboard --logdir runs/
```

## Results

### Elevator Optimization Metrics
- **Average Reward**: Tracks cumulative reward per episode
- **Actor Loss**: Policy network training loss
- **Critic Loss**: Value function approximation loss
- **Passenger Wait Time**: Average time passengers wait for elevators
- **Throughput**: Number of passengers served per time unit

### Route Planning Performance
- **Path Length**: Total distance of calculated routes
- **Computation Time**: Time required for route calculation
- **Route Quality**: Comparison with optimal paths

## Inference

### Elevator System
```python
from agent.agent import Agent
from environment.Building import Building

# Load trained model
agent = Agent(device, lift_num, building_height, max_people_in_floor, max_people_in_elevator, action_dim, K_epoch, gamma, lmbda, lr_rate, eps_clip, critic_coef, minibatch_size)
agent.load_state_dict(torch.load('./model_weights/model_1000'))

# Run inference
building = Building(lift_num, building_height, max_people_in_floor, max_people_in_elevator)
# ... inference loop
```

### Route Planning
```python
from routing import Planner

planner = Planner()
lat1, long1 = planner.get_lat_long_from_address("New York, NY")
lat2, long2 = planner.get_lat_long_from_address("Boston, MA")
response = planner.get_directions_response(lat1, long1, lat2, long2)
map_obj = planner.create_map(response)
map_obj.save('route.html')
```

## Model Card

### Intended Use
- **Elevator System**: Optimize passenger flow in multi-story buildings, reduce wait times, and improve energy efficiency
- **Route Planning**: Provide efficient navigation between geographic locations for various transportation modes

### Limitations
- **Elevator System**: Requires retraining for different building configurations
- **Route Planning**: Dependent on OpenStreetMap data availability and API rate limits
- **General**: Training requires significant computational resources for optimal performance

### Performance Characteristics
- **Training Time**: 2-4 hours on GPU for 1000 epochs
- **Inference Speed**: Real-time decision making for elevator control
- **Memory Usage**: ~2GB RAM for typical building configurations

## Roadmap

- [ ] **Multi-objective Optimization**: Balance wait time, energy consumption, and passenger comfort
- [ ] **Real-time Adaptation**: Dynamic adjustment to changing passenger patterns
- [ ] **Multi-building Coordination**: Extend to campus or city-wide elevator networks
- [ ] **Advanced Routing**: Integration of traffic data and real-time conditions
- [ ] **Web Interface**: Deploy as web service with interactive dashboard
- [ ] **Mobile Integration**: Develop mobile app for route planning
- [ ] **Performance Optimization**: Implement parallel training and inference
- [ ] **Documentation**: Add comprehensive API documentation and tutorials 