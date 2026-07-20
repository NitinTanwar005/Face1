import numpy as np
a=np.arange(32).reshape(4,4,2)
print(a)
print(a[2::,:2:,:2:])