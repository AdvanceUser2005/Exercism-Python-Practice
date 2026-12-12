
EXPECTED_BAKE_TIME = 40
PREPARATION_TIME = 10

def bake_time_remaining(elapsed_bake_time:int)->int:
    """Computes the remaining time for the lasagna in the oven"""
    return int((EXPECTED_BAKE_TIME - elapsed_bake_time))
    
def preparation_time_in_minutes(number_of_layers):
    """Computes the preperation time (total) by computing with all the layers taken in"""
    return number_of_layers * 2

def elapsed_time_in_minutes(number_of_layers, elapsed_bake_time):
    """Calculates total time spent in minutes"""
    total_time = preparation_time_in_minutes(number_of_layers) + elapsed_bake_time
    return total_time
