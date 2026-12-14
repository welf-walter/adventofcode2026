from __future__ import annotations  # to allow self-references 🙄
from abc import ABC, abstractmethod

class State(ABC):
    pass

def example_action(before:State, _context) -> State:
    """return None if action cannot be done"""
    pass

def shortest_path(start_state:State, actions, is_terminal, context) -> int:
    """find number of shortest list of actions that result in a state which is_terminal"""
    todo = [(start_state,0)]
    cost_per_state = dict()
    while todo:
        (current,current_cost) = todo.pop()
        #print(f"{pos}")
        for action in actions:
            next_cost = current_cost + 1
            next = action(current, context)
            #print(f"  {action.__name__} { current }: {next} {next_cost}")
            if next != None:
                if is_terminal(next):
                    return next_cost
                if not next in cost_per_state or cost_per_state[next] > next_cost:
                    cost_per_state[next] = next_cost
                    todo.append((next,next_cost))
        # sort so that the last entry has lowest cost
        todo.sort(key=lambda tuple: -tuple[1])
    return None
    #raise Exception(f"No solution found for {start_state}")
