import numpy as np
class SlimeAttention:
    def route(self, flows):
        return flows / np.sum(flows)