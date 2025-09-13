# ========================================
# Section 3: Applying Math with Variables
# ========================================

# Variables let us use math with stored values
# Remember: always keep consistent units (best to use SI)

# Example A: Speed calculations
# Speed = Distance / Time

distance = 5  # meters
time = 3      # seconds

speed = distance / time

print("\nSpeed example:")
print(speed)  # 1.666..., meters/second

# Fairly basic idea, feel free to skip the rest of the examples (there is a mini challenge at the end!!)

# Example B: Force calculation
# Force = Mass * Acceleration

mass = 10         # kilograms
acceleration = 2  # meters/second^2

force = mass * acceleration

print("\nForce example:")
print(force)  # 20 Newtons


# Example C: Kinetic energy
# KE = 0.5 * Mass * Velocity^2

mass = 4          # kilograms
velocity = 3      # meters/second

kinetic_energy = 0.5 * mass * velocity**2

print("\nKinetic Energy example:")
print(kinetic_energy)  # 18 Joules


# Example D: Area of a rectangle
# Area = Length * Width

length = 6  # meters
width = 2   # meters

area = length * width

print("\nArea example:")
print(area)  # 12 square meters


# Example E: Simple interest in finance
# Interest = Principal * Rate * Time

principal = 1000   # dollars
rate = 0.05        # 5% as decimal
time = 2           # years

interest = principal * rate * time

print("\nSimple Interest example:")
print(interest)  # 100 dollars


# Example F: Density
# Density = Mass / Volume

mass = 50    # kilograms
volume = 25  # cubic meters

density = mass / volume

print("\nDensity example:")
print(density)  # 2 kg/m^3


# Example G: Ohm's Law (Electronics)
# Voltage = Current * Resistance

current = 3   # amperes
resistance = 5  # ohms

voltage = current * resistance

print("\nOhm's Law example:")
print(voltage)  # 15 Volts


# Example H: Work done
# Work = Force * Distance

force = 20      # Newtons
distance = 4    # meters

work = force * distance

print("\nWork example:")
print(work)  # 80 Joules


# Example I: Pressure
# Pressure = Force / Area

force = 200  # Newtons
area = 50    # square meters

pressure = force / area

print("\nPressure example:")
print(pressure)  # 4 Pascals


# Example J: Volume of a cube
# Volume = Side^3

side = 3  # meters

volume = side**3

print("\nCube Volume example:")
print(volume)  # 27 cubic meters

# ===============================
# Mini Challenge
# ===============================
# Answer the following math question using variables as your working, and print the answer:
"""
Mary bought 9/10m of ribbon.
She used 5/6 of it to tie a present.
With the remaining ribbon, she used it to make 3 bows.
How much ribbon was used to make 1 bow?
"""
