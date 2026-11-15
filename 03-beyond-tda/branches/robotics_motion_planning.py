#!/usr/bin/env python3
"""
Branch 17: Algorithmic Robotics & Motion Planning
Companion Implementation: robotics_motion_planning.py

Provides standard-library Python 3 implementations for:
1. 2D Configuration Space (C-space) with polygonal, rectangular, and circular obstacles.
2. Rapidly-exploring Random Trees (RRT) with goal biasing and collision checking.
3. Asymptotically Optimal RRT* (Karaman & Frazzoli 2011) with neighborhood rewiring.

Zero external dependencies (pure Python math & random).
"""

from __future__ import annotations

import math
import random
from typing import List, Optional, Sequence, Tuple


# ---------------------------------------------------------------------------
# 1. 2D Configuration Space & Collision Detection Geometry
# ---------------------------------------------------------------------------

class CircularObstacle:
    """Circular obstacle in 2D C-space defined by center (x, y) and radius r."""

    def __init__(self, cx: float, cy: float, radius: float):
        self.cx = cx
        self.cy = cy
        self.r = radius

    def contains_point(self, x: float, y: float) -> bool:
        """Checks if point (x, y) lies inside or on the obstacle boundary."""
        dx = x - self.cx
        dy = y - self.cy
        return (dx * dx + dy * dy) <= (self.r * self.r)

    def intersects_segment(self, p1: Tuple[float, float], p2: Tuple[float, float]) -> bool:
        """Checks if line segment p1-p2 intersects the circle."""
        x1, y1 = p1
        x2, y2 = p2
        dx = x2 - x1
        dy = y2 - y1
        dr2 = dx * dx + dy * dy
        if dr2 < 1e-12:
            return self.contains_point(x1, y1)

        # Projection parameter t of center onto segment line
        t = ((self.cx - x1) * dx + (self.cy - y1) * dy) / dr2
        t = max(0.0, min(1.0, t))
        closest_x = x1 + t * dx
        closest_y = y1 + t * dy
        return self.contains_point(closest_x, closest_y)


class RectangularObstacle:
    """Axis-aligned rectangular obstacle in 2D C-space."""

    def __init__(self, x_min: float, y_min: float, x_max: float, y_max: float):
        self.x_min = min(x_min, x_max)
        self.y_min = min(y_min, y_max)
        self.x_max = max(x_min, x_max)
        self.y_max = max(y_min, y_max)

    def contains_point(self, x: float, y: float) -> bool:
        """Checks if point (x, y) lies inside the rectangle."""
        return (self.x_min <= x <= self.x_max) and (self.y_min <= y <= self.y_max)

    def intersects_segment(self, p1: Tuple[float, float], p2: Tuple[float, float]) -> bool:
        """Checks if segment p1-p2 intersects the rectangle (Liang-Barsky test)."""
        x1, y1 = p1
        x2, y2 = p2
        dx = x2 - x1
        dy = y2 - y1

        p = [-dx, dx, -dy, dy]
        q = [x1 - self.x_min, self.x_max - x1, y1 - self.y_min, self.y_max - y1]

        u1 = 0.0
        u2 = 1.0

        for pi, qi in zip(p, q):
            if pi == 0.0:
                if qi < 0.0:
                    return False
            else:
                t = qi / pi
                if pi < 0.0:
                    if t > u2:
                        return False
                    if t > u1:
                        u1 = t
                else:
                    if t < u1:
                        return False
                    if t < u2:
                        u2 = t

        return u1 <= u2


class ConfigurationSpace2D:
    """2D Euclidean Configuration Space C = [x_min, x_max] x [y_min, y_max] with obstacles."""

    def __init__(
        self,
        bounds: Tuple[float, float, float, float] = (0.0, 0.0, 100.0, 100.0),
    ):
        self.x_min, self.y_min, self.x_max, self.y_max = bounds
        self.circular_obstacles: List[CircularObstacle] = []
        self.rectangular_obstacles: List[RectangularObstacle] = []

    def add_circle(self, cx: float, cy: float, radius: float) -> None:
        """Adds a circular obstacle."""
        self.circular_obstacles.append(CircularObstacle(cx, cy, radius))

    def add_box(self, x_min: float, y_min: float, x_max: float, y_max: float) -> None:
        """Adds a rectangular box obstacle."""
        self.rectangular_obstacles.append(RectangularObstacle(x_min, y_min, x_max, y_max))

    def is_in_bounds(self, x: float, y: float) -> bool:
        """Checks if point is within configuration space bounds."""
        return (self.x_min <= x <= self.x_max) and (self.y_min <= y <= self.y_max)

    def is_collision_free_point(self, x: float, y: float) -> bool:
        """Returns True if point (x, y) is inside bounds and outside all obstacles."""
        if not self.is_in_bounds(x, y):
            return False
        for c in self.circular_obstacles:
            if c.contains_point(x, y):
                return False
        for r in self.rectangular_obstacles:
            if r.contains_point(x, y):
                return False
        return True

    def is_collision_free_segment(
        self, p1: Tuple[float, float], p2: Tuple[float, float]
    ) -> bool:
        """Returns True if line segment between p1 and p2 is collision-free."""
        if not self.is_in_bounds(p1[0], p1[1]) or not self.is_in_bounds(p2[0], p2[1]):
            return False
        for c in self.circular_obstacles:
            if c.intersects_segment(p1, p2):
                return False
        for r in self.rectangular_obstacles:
            if r.intersects_segment(p1, p2):
                return False
        return True


# ---------------------------------------------------------------------------
# 2. Tree Representation & Rapidly-exploring Random Tree (RRT)
# ---------------------------------------------------------------------------

class TreeNode:
    """Represents a state in the motion planning search tree."""

    __slots__ = ("x", "y", "parent", "cost", "children")

    def __init__(self, x: float, y: float, parent: Optional[TreeNode] = None, cost: float = 0.0):
        self.x = x
        self.y = y
        self.parent = parent
        self.cost = cost
        self.children: List[TreeNode] = []
        if parent is not None:
            parent.children.append(self)

    @property
    def point(self) -> Tuple[float, float]:
        return self.x, self.y


def euclidean_distance(p1: Tuple[float, float], p2: Tuple[float, float]) -> float:
    """Euclidean metric in R^2."""
    dx = p1[0] - p2[0]
    dy = p1[1] - p2[1]
    return math.sqrt(dx * dx + dy * dy)


class RRTPlanner:
    """
    Rapidly-exploring Random Tree (RRT) motion planner.
    Explores configuration space by biasing tree expansion towards unvisited regions.
    """

    def __init__(
        self,
        c_space: ConfigurationSpace2D,
        step_size: float = 5.0,
        goal_bias: float = 0.05,
        seed: int | None = None,
    ):
        self.c_space = c_space
        self.step_size = step_size
        self.goal_bias = goal_bias
        self.rng = random.Random(seed)
        self.nodes: List[TreeNode] = []

    def sample_state(self, goal: Tuple[float, float]) -> Tuple[float, float]:
        """Samples random state in C-space with goal-biasing probability."""
        if self.rng.random() < self.goal_bias:
            return goal
        rx = self.rng.uniform(self.c_space.x_min, self.c_space.x_max)
        ry = self.rng.uniform(self.c_space.y_min, self.c_space.y_max)
        return rx, ry

    def nearest_neighbor(self, target: Tuple[float, float]) -> TreeNode:
        """Finds closest node in the tree to target."""
        best_node = self.nodes[0]
        best_dist = euclidean_distance(best_node.point, target)
        for node in self.nodes[1:]:
            d = euclidean_distance(node.point, target)
            if d < best_dist:
                best_dist = d
                best_node = node
        return best_node

    def steer(
        self, from_node: TreeNode, target: Tuple[float, float]
    ) -> Tuple[float, float]:
        """Steps towards target from from_node by at most self.step_size."""
        dist = euclidean_distance(from_node.point, target)
        if dist <= self.step_size:
            return target
        theta = math.atan2(target[1] - from_node.y, target[0] - from_node.x)
        return from_node.x + self.step_size * math.cos(theta), from_node.y + self.step_size * math.sin(theta)

    def plan(
        self,
        start: Tuple[float, float],
        goal: Tuple[float, float],
        max_iterations: int = 2000,
        goal_threshold: float = 5.0,
    ) -> Optional[List[Tuple[float, float]]]:
        """
        Executes RRT expansion to find collision-free trajectory from start to goal.
        Returns:
            List of (x, y) coordinates representing trajectory, or None if failed.
        """
        if not self.c_space.is_collision_free_point(start[0], start[1]):
            raise ValueError(f"Start {start} is in collision")
        if not self.c_space.is_collision_free_point(goal[0], goal[1]):
            raise ValueError(f"Goal {goal} is in collision")

        root = TreeNode(start[0], start[1], None, 0.0)
        self.nodes = [root]

        for _ in range(max_iterations):
            q_rand = self.sample_state(goal)
            q_near = self.nearest_neighbor(q_rand)
            q_new = self.steer(q_near, q_rand)

            if self.c_space.is_collision_free_segment(q_near.point, q_new):
                edge_cost = euclidean_distance(q_near.point, q_new)
                new_node = TreeNode(q_new[0], q_new[1], q_near, q_near.cost + edge_cost)
                self.nodes.append(new_node)

                # Check if goal region reached
                if euclidean_distance(new_node.point, goal) <= goal_threshold:
                    if self.c_space.is_collision_free_segment(new_node.point, goal):
                        goal_cost = euclidean_distance(new_node.point, goal)
                        goal_node = TreeNode(goal[0], goal[1], new_node, new_node.cost + goal_cost)
                        self.nodes.append(goal_node)
                        return self._extract_path(goal_node)

        return None

    def _extract_path(self, node: TreeNode) -> List[Tuple[float, float]]:
        """Backtracks from goal node to root to produce path."""
        path = []
        cur: Optional[TreeNode] = node
        while cur is not None:
            path.append((cur.x, cur.y))
            cur = cur.parent
        path.reverse()
        return path


# ---------------------------------------------------------------------------
# 3. Asymptotically Optimal RRT* (Karaman & Frazzoli 2011)
# ---------------------------------------------------------------------------

class RRTStarPlanner(RRTPlanner):
    """
    RRT* Motion Planner: guarantees asymptotic convergence to the optimal path
    by dynamically rewiring the search tree inside a shrinking neighborhood.
    """

    def __init__(
        self,
        c_space: ConfigurationSpace2D,
        step_size: float = 5.0,
        goal_bias: float = 0.05,
        gamma_rrt: float = 30.0,
        seed: int | None = None,
    ):
        super().__init__(c_space, step_size, goal_bias, seed)
        self.gamma = gamma_rrt

    def near_neighbors(self, point: Tuple[float, float]) -> List[TreeNode]:
        """Finds all nodes within the shrinking ball radius r_n."""
        n = len(self.nodes)
        # Karaman & Frazzoli radius: gamma * (log n / n)^(1/d)
        radius = min(
            self.step_size * 2.5,
            self.gamma * math.sqrt(math.log(n + 1) / (n + 1)),
        )
        radius = max(radius, self.step_size)
        return [node for node in self.nodes if euclidean_distance(node.point, point) <= radius]

    def _update_child_costs(self, node: TreeNode) -> None:
        """Recursively updates costs of children after rewiring."""
        for child in node.children:
            child.cost = node.cost + euclidean_distance(node.point, child.point)
            self._update_child_costs(child)

    def plan(
        self,
        start: Tuple[float, float],
        goal: Tuple[float, float],
        max_iterations: int = 2000,
        goal_threshold: float = 5.0,
    ) -> Optional[List[Tuple[float, float]]]:
        """
        Executes RRT* expansion and tree rewiring.
        """
        root = TreeNode(start[0], start[1], None, 0.0)
        self.nodes = [root]
        best_goal_node: Optional[TreeNode] = None

        for _ in range(max_iterations):
            q_rand = self.sample_state(goal)
            q_near = self.nearest_neighbor(q_rand)
            q_new = self.steer(q_near, q_rand)

            if not self.c_space.is_collision_free_segment(q_near.point, q_new):
                continue

            near_nodes = self.near_neighbors(q_new)

            # 1. Choose Best Parent among near neighbors
            min_parent = q_near
            min_cost = q_near.cost + euclidean_distance(q_near.point, q_new)

            for neighbor in near_nodes:
                d = euclidean_distance(neighbor.point, q_new)
                if neighbor.cost + d < min_cost:
                    if self.c_space.is_collision_free_segment(neighbor.point, q_new):
                        min_parent = neighbor
                        min_cost = neighbor.cost + d

            new_node = TreeNode(q_new[0], q_new[1], min_parent, min_cost)
            self.nodes.append(new_node)

            # 2. Rewire Tree: check if near neighbors can improve cost through new_node
            for neighbor in near_nodes:
                if neighbor == min_parent:
                    continue
                d = euclidean_distance(new_node.point, neighbor.point)
                if new_node.cost + d < neighbor.cost:
                    if self.c_space.is_collision_free_segment(new_node.point, neighbor.point):
                        # Rewire: remove neighbor from old parent children
                        if neighbor.parent is not None:
                            neighbor.parent.children.remove(neighbor)
                        neighbor.parent = new_node
                        neighbor.cost = new_node.cost + d
                        new_node.children.append(neighbor)
                        self._update_child_costs(neighbor)

            # 3. Check connection to goal
            if euclidean_distance(new_node.point, goal) <= goal_threshold:
                if self.c_space.is_collision_free_segment(new_node.point, goal):
                    g_cost = new_node.cost + euclidean_distance(new_node.point, goal)
                    if best_goal_node is None or g_cost < best_goal_node.cost:
                        best_goal_node = TreeNode(goal[0], goal[1], new_node, g_cost)

        if best_goal_node is not None:
            return self._extract_path(best_goal_node)
        return None


# ---------------------------------------------------------------------------
# Self-Verification Unit
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    print("Testing robotics_motion_planning module...")

    # 1. Setup C-Space with obstacles
    cspace = ConfigurationSpace2D(bounds=(0.0, 0.0, 100.0, 100.0))
    # Circular obstacle in center
    cspace.add_circle(cx=50.0, cy=50.0, radius=15.0)
    # Box obstacle
    cspace.add_box(x_min=20.0, y_min=70.0, x_max=40.0, y_max=90.0)

    start = (10.0, 10.0)
    goal = (90.0, 90.0)

    # 2. Test RRT
    rrt = RRTPlanner(cspace, step_size=5.0, goal_bias=0.1, seed=42)
    path_rrt = rrt.plan(start, goal, max_iterations=1500)
    assert path_rrt is not None
    print(f"RRT Path found: {len(path_rrt)} waypoints.")
    # Verify path is collision-free
    for i in range(len(path_rrt) - 1):
        assert cspace.is_collision_free_segment(path_rrt[i], path_rrt[i + 1])

    # 3. Test RRT*
    rrt_star = RRTStarPlanner(cspace, step_size=5.0, goal_bias=0.1, gamma_rrt=40.0, seed=42)
    path_star = rrt_star.plan(start, goal, max_iterations=1500)
    assert path_star is not None
    print(f"RRT* Path found: {len(path_star)} waypoints.")
    for i in range(len(path_star) - 1):
        assert cspace.is_collision_free_segment(path_star[i], path_star[i + 1])

    print("All robotics_motion_planning tests passed cleanly!")
