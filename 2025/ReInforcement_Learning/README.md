# Q-Learning Agent for Grid Navigation 🚗

This project demonstrates a **Q-Learning agent** navigating a grid-like environment (`streets`) to reach a goal efficiently.  

## Project Overview
- The agent learns an **optimal policy** using a **Q-table**, which stores the expected reward for each state-action pair.
- The agent chooses actions to maximize cumulative reward and reach the goal in as few steps as possible.
- The code includes **step-by-step visualization** of the agent moving through the environment.
- Performance is measured by **average steps per trip** — fewer steps indicate better learning.

## Key Concepts
- **Q-Learning:** A model-free reinforcement learning algorithm.
- **State:** Current position of the agent in the grid.
- **Action:** Move options (up, down, left, right).
- **Reward:** Feedback signal guiding the agent.
- **Policy:** The strategy derived from the Q-table.

## Usage
1. Train the Q-learning agent to populate the Q-table.
2. Run the visualization code to see the agent navigate.
3. Observe the average number of steps per trip as a performance metric.
