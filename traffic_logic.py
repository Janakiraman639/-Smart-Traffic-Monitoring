class TrafficController:

    def __init__(self):

        self.lane_times = [5,5,5,5]
        self.active_lane = 0

    def update(self, lane_counts):

        max_lane = lane_counts.index(max(lane_counts))

        self.active_lane = max_lane

        timers = [5,5,5,5]
        timers[max_lane] = 20

        self.lane_times = timers

        return self.active_lane, timers

    def get_status(self, lane_index):

        if lane_index == self.active_lane:
            return "ACTIVE"

        return "WAITING"