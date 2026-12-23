# Libraries used

import decimal # decimal library
import numpy as np # numpy library
import matplotlib.pyplot as plt # matplotlib library (for the plot)

# Widths of the doors between rooms

L12 = 125 # Door width, room 1-->2
L23 = 100 # Door width, room 2 -->3
L34 = 75 # Door width, room 3 -->4
L45 = 75 # Door width, room 4 --> 5
L51 = 75 # Door width, room 5-->1

# Number of rooms

n = 5

# Number of flies per room (initial conditions, no unit)

s1 = 50 # room 1
s2 = 0 # room 2
s3 = 0 # room 3
s4 = 0 # room 4
s5 = 0 # room 5

# Initial distribution of the flies

M = np.array([s1,s2,s3,s4,s5])

# Transition matrix of the process

T = np.array([[0,(L12)/(L12 + L23),0,0,(L51)/(L51+L45)],[(L12)/(L12+L51),0,(L23)/(L23+L34),0,0],[0,(L23)/(L12+L23),0,(L34)/(L45+L34),0],[0,0,(L34)/(L34+L23),0,(L45)/(L45+L51)],[(L51)/(L12+L51),0,0,(L45)/(L34+L45),0]])
A=T

# Initial value of the eigenvalue

z = 0.78

# Inverse power algorithm

def inverse_power(A, z):
    precision = 1e-6
    r = abs(decimal.Decimal(str(precision)).as_tuple().exponent) 
    I = np.identity(n)
    try:
        R = np.linalg.inv(A - z * I)
        q = z
        x = M
        conv = False
        variation = dict()
        variation[q] = x / np.linalg.norm(x)
        while not conv: # Several iterations from the second to the first eigenvalue, for the values over time
            y = np.dot(R, x)
            x = y / np.linalg.norm(y)
            prec_q = q
            q = np.dot(x, np.dot(A, x))
            variation[q] = np.around(x, r)
            cauchy = np.linalg.norm(q - prec_q)
            conv = cauchy <= precision
        return q, x, variation
    except np.linalg.LinAlgError: # If the chosen z is an eigenvalue, return an error
        print(z, 'is an eigenvalue')
        raise
 
# Probability of presence converted into numbers of flies.
 
def to_counts(x):
    return np.sum(M) / np.sum(x) * x

# Plot of the number of flies over time 

def plot_variation(variation):
    plt.figure()
    legend = []
    for i in range(n):
        variation_room_i = []
        for q in variation:
            variation_room_i.append(to_counts(variation[q])[i])
        plt.plot(variation_room_i)
        legend.append('Room ' + str(i + 1))
    plt.legend(legend)
    plt.title('Number of flies per room\n' +
              'init = ' + str(M) + ' n = ' + str(np.sum(M)) + ' z = ' + str(z))
    plt.xlabel('Iteration')
    plt.ylabel('Number of flies')

# Display the results and the plot over time.

def show_results(q,variation,x):
    print('\nSteady state:\n', 'Eigenvector for the largest eigenvalue', q, 'is:\n', x,)
    print('Steady-state distribution of the flies:',to_counts(x))
    print('\nVariation over time:')
    print ('The initial distribution of the flies corresponds to the initial eigenvalue q')
    print("x is the distribution of the flies for its eigenvalue q")
    for q in variation:
        x = variation[q]
        print('q =', q, '=> x =',to_counts(x))
    plot_variation(variation)
    plt.show()

print('Transition matrix of the process:\n', A)

# If the eigenvalue equals the chosen z, return an error

try:
    q, variation, x = inverse_power(A, z)
    show_results(q, x, variation)
except np.linalg.LinAlgError:
    print('the chosen z is already an eigenvalue') 
