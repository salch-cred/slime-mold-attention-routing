from src.model import SlimeAttention
import numpy as np
s = SlimeAttention()
print('Routed attention:', s.route(np.array([1.0, 4.0, 5.0])))