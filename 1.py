# Q.3 )  # McCulloch-Pitts Neural Network for ANDNOT

w1 = 1
w2 = -1
theta = 1

inputs = [(0,0), (0,1), (1,0), (1,1)]

print("x1  x2  Output")
print("----------------")

for x1, x2 in inputs:
    net = (w1 * x1) + (w2 * x2)
    if net >= theta:
        output = 1
    else:
        output = 0

    print(x1, " ", x2, "   ", output)