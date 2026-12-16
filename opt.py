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

def example_cost_action(before:State, _context) -> tuple[State,int]:
    """return None if action cannot be done, otherwise return (newstate,costs_for_action)
       cost must be > 0 !!
    """
    pass

def cheapest_path(start_state:State, cost_actions, is_terminal, context) -> int:
    """find number of shortest list of actions that result in a state which is_terminal"""
    todo = [(start_state,0)]
    cost_per_state = dict()
    final_cost = None
    while todo:
        (current,current_cost) = todo.pop()
        # have we already a better solution?
        if not final_cost is None and current_cost >= final_cost:
            #print(f"Stop at {current} because {current_cost}>{final_cost}")
            continue
        #print(f"{current}")
        for action in cost_actions:
            action_result = action(current, context)
            if action_result is None:
                continue
            (next, additional_cost) = action_result
            next_cost = current_cost + additional_cost
            #print(f"  {action.__name__} { current }: {next} {next_cost}")
            if next != None:
                if is_terminal(next):
                    if final_cost is None or final_cost > next_cost:
                        #print(f"New cheapest path: { final_cost } -> { next_cost }")
                        final_cost = next_cost
                if not next in cost_per_state or cost_per_state[next] > next_cost:
                    cost_per_state[next] = next_cost
                    todo.append((next,next_cost))
        # sort so that the last entry has lowest cost
        todo.sort(key=lambda tuple: -tuple[1])
    return final_cost
    #raise Exception(f"No solution found for {start_state}")
