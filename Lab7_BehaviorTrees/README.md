LAB 7: Implementing Behavior Trees with Python for Autonomous Agents

Course: BDA403-6N – Agentic AI
Class: 6BDA
Experiment: Campus Delivery Robot

1. Aim

To design and implement a Behavior Tree (BT) using Python and the py_trees library to control an autonomous campus delivery robot.

2. Objective

* To understand the working of Behavior Trees in autonomous agents.
* To implement custom condition and action behaviours.
* To use Selector and Sequence nodes to control robot decisions.
* To use a Blackboard for sharing information between behaviours.
* To implement decorators such as Retry and Inverter.
* To execute and test the robot under different conditions.

3. Introduction

A Behavior Tree is a decision-making structure used to control the actions of an autonomous agent. It helps an agent decide what action to perform based on the current situation.

In this experiment, we developed a campus delivery robot that delivers parcels from the campus office to staff rooms.

The robot checks its battery, picks up parcels, moves towards the destination, handles obstacles, delivers parcels and returns to the charging dock.

Behavior Trees make it easier to organize actions and conditions into a structured hierarchy.

4. Software Requirements

* Python 3.10 or later
* Google Colab
* py_trees library
* pydot library

5. Theory

5.1 Behavior Tree

A Behavior Tree consists of different nodes connected in a hierarchical structure. Each node performs a specific task or makes a decision.

The main types of nodes used in this experiment are:

1. Selector

A Selector tries its child nodes one by one until one succeeds. It is also called a Fallback node.

In our project, the Selector gives priority to the recharge branch before the delivery branch.

2. Sequence

A Sequence executes its child nodes in order. It continues when a child succeeds and stops if a child fails or is still running.

In our project, the Sequence controls the delivery process step by step.

3. Decorators

Decorators modify the behaviour of another node.

We used two decorators:

* Retry: Allows the robot to attempt movement again when an attempt fails.
* Inverter: Reverses the result of a child node. SUCCESS becomes FAILURE and FAILURE becomes SUCCESS.

4. Blackboard

A Blackboard is shared memory used by different behaviours to exchange information.

Our robot uses the Blackboard to store:

* Battery level
* Parcel availability
* Obstacle status
* Robot position
* Delivery status

5.2 Custom Behaviours

We created custom behaviour classes by extending py_trees.behaviour.Behaviour.

Condition Behaviours:

* BatteryOK: Checks whether the battery is sufficient.
* BatteryLow: Checks whether the battery is below 20%.
* ParcelAvailable: Checks whether a parcel is available.
* PathClear: Checks whether the path is free from obstacles.

Action Behaviours:

* GoToDock: Moves the robot to the charging dock and recharges it.
* PickParcel: Picks up the available parcel.
* MoveToDestination: Moves the robot towards the staff room over multiple ticks.
* DeliverParcel: Delivers the parcel.
* ReturnToDock: Returns the robot to the charging dock.
* AlternateRoute: Clears the blocked path and allows the robot to use another route.

Each behaviour returns SUCCESS, FAILURE or RUNNING depending on its execution.

5.3 Tick Mechanism

A tick is one execution cycle of a Behavior Tree.

During each tick, the tree checks conditions and executes the required actions. Some actions may take multiple ticks to complete.

In our project, the robot takes multiple ticks to reach its destination.

6. Implementation

The implementation was performed in Google Colab using Python and the py_trees library.

The following steps were performed:

1. Installed the required Python libraries.
2. Imported the necessary modules.
3. Created and initialized the Blackboard.
4. Defined custom condition behaviours.
5. Defined custom action behaviours.
6. Created a Recharge Sequence and a Delivery Sequence.
7. Combined both sequences using a root Selector.
8. Added Retry and Inverter decorators.
9. Created primary and alternate route handling.
10. Connected all nodes to form the complete Behavior Tree.
11. Executed the tree using a tick loop.
12. Generated a visual representation of the tree.

7. Behavior Tree Design

The Campus Delivery Robot uses a root Selector with two main branches.

Recharge Branch:

The robot first checks whether its battery is below 20%. If the battery is low, it moves to the charging dock and recharges to 100%.

Delivery Branch:

If the battery is sufficient, the robot checks parcel availability, picks up the parcel, selects a suitable route, moves to the staff room, delivers the parcel and returns to the charging dock.

Obstacle Handling:

When an obstacle blocks the primary path, the robot attempts movement again using the Retry decorator. If movement continues to fail, the alternate route is selected. The Inverter decorator helps detect the blocked path by reversing the result of the PathClear condition.

8. Scenario Testing

The Behavior Tree was tested under three different conditions.

Scenario A: Normal Delivery

The robot started with 100% battery and no obstacles.

* The battery condition was checked.
* The parcel was picked up successfully.
* The robot moved towards the staff room.
* The parcel was delivered.
* The robot returned to the charging dock.

Final Result:

* Battery: 82%
* Parcel Available: False
* Delivered: True
* Robot Position: Dock

Status: Successful

Scenario B: Low Battery

The robot started with only 10% battery.

* The root Selector checked the recharge branch first.
* The BatteryLow condition returned SUCCESS.
* The robot moved to the charging dock.
* The battery was recharged to 100%.
* The delivery branch was not executed during this run.

Final Result:

* Battery: 100%
* Parcel Available: True
* Delivered: False
* Robot Position: Dock

Status: Successful

Scenario C: Obstacle on the Path

The robot started with 100% battery, but an obstacle blocked its primary path.

* The robot detected the obstacle.
* The Retry decorator attempted movement again.
* The Inverter helped identify the blocked path.
* The robot selected the alternate route.
* The obstacle was cleared.
* The robot reached the staff room and delivered the parcel.
* The robot returned to the charging dock.

Status: Successful

9. Behavior Tree vs Finite State Machine (FSM)

A Behavior Tree is easier to extend than a Finite State Machine because it organizes tasks into separate and reusable nodes.

In an FSM, adding a new behaviour may require creating additional states and modifying several transitions. This can make the system complicated as the number of states increases.

In a Behavior Tree, new conditions and actions can be added as separate nodes without changing the entire structure.

For example, if our campus robot needs to handle another obstacle type or deliver urgent parcels first, we can add new behaviours or branches to the existing tree.

Therefore, Behavior Trees provide better modularity, flexibility and easier maintenance for autonomous agents.

10. Result

The Campus Delivery Robot was successfully implemented using Python and the py_trees library.

The Behavior Tree successfully demonstrated battery checking, parcel pickup, movement, delivery, obstacle handling, alternate route selection and returning to the charging dock.

The three test scenarios demonstrated how the robot responds to changing conditions using Selector, Sequence, Blackboard and Decorator nodes.

11. Conclusion

Through this experiment, we learned how Behavior Trees can be used to control autonomous agents. We implemented different condition and action behaviours and connected them using Selector and Sequence nodes.

We also understood the importance of Blackboard memory, decorators and tick-based execution.

The experiment demonstrated that Behavior Trees provide a flexible and organized way to design intelligent autonomous systems. They are easier to extend and maintain compared to traditional Finite State Machines.
