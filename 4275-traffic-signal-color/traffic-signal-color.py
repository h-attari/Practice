class Solution:
    def trafficSignal(self, timer: int) -> str:
        signal_dict = {
            0: "Green",
            30: "Orange"
        }
        if timer not in signal_dict and (timer <= 30 or timer > 90):
            return "Invalid"
        return signal_dict.get(timer, "Red")