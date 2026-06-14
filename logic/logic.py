from structures import Stack


class CargoHold:
    def __init__(self):
        self.stack = Stack()

    def add_barrel(self, fuel_type):
        self.stack.push(fuel_type)

    def remove_barrel(self):
        return self.stack.pop()

    def is_empty(self):
        return self.stack.is_empty()


class BargeSimulator:
    def __init__(self, n_docks, k_holds, p_max_barrels):
        self.n_docks = n_docks
        self.k_holds = k_holds
        self.p_max_barrels = p_max_barrels
        self.holds = {i: CargoHold() for i in range(1, k_holds + 1)}
        self.current_total_barrels = 0
        self.max_barrels_observed = 0

    def process_operation(self, op_type, hold_index, fuel_type):
        if hold_index < 1 or hold_index > self.k_holds:
            return False

        if op_type == '+':
            if self.current_total_barrels >= self.p_max_barrels:
                return False

            self.holds[hold_index].add_barrel(fuel_type)
            self.current_total_barrels += 1

            if self.current_total_barrels > self.max_barrels_observed:
                self.max_barrels_observed = self.current_total_barrels

        elif op_type == '-':
            if self.holds[hold_index].is_empty():
                return False

            actual_fuel_type = self.holds[hold_index].remove_barrel()

            if actual_fuel_type != fuel_type:
                return False

            self.current_total_barrels -= 1
        else:
            return False

        return True

    def check_final_state(self):
        if self.current_total_barrels != 0:
            return False
        for hold_index in self.holds:
            if not self.holds[hold_index].is_empty():
                return False
        return True

    def get_max_barrels(self):
        return self.max_barrels_observed