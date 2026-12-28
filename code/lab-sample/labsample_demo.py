# %%
from lab_sample import LabSample    

# ------ Printing LabSample Info ------ #

# %%
# Printing class Docstring
print(LabSample.__doc__)

# %%
# Printing all available methods
print(dir(LabSample))

# %%
# Printing only public facing methods
all_members = dir(LabSample)
public_members = [attr for attr in all_members if not attr.startswith('__')]
print(public_members)

# ---- Example instances of LabSample ----
# %%
# Sample 1: pH measurements
print('-'*20)
sample_ph = LabSample("PH-017", "pH")
sample_ph.add_measurement(6.98)
sample_ph.add_measurement(7.01)
sample_ph.add_measurement(6.99)

print(sample_ph)                       
print("Mean:", sample_ph.mean())
print("Stdev:", sample_ph.stdev())
print("Within 7.00 ± 0.05:", sample_ph.within_tolerance(7.00, 0.05))

print(sample_ph.__str__())

print('-'*20)

# %%
# Sample 2: voltage measurements
print('-'*20)
sample_v = LabSample("V-204", "V")
sample_v.add_measurement(4.93)
sample_v.add_measurement(4.88)
sample_v.add_measurement(4.91)
sample_v.add_measurement(4.90)

print(sample_v)
print("Mean:", sample_v.mean())
print("Stdev:", sample_v.stdev())
print("Within 5.00 ± 0.10:", sample_v.within_tolerance(5.00, 0.10))

print(sample_v.__str__())

print('-'*20)

# %%
# Sample 3: empty sample (shows the "no data yet" behavior)
print('-'*20)
sample_empty = LabSample("MASS-003", "g")

print(sample_empty)
print("Mean:", sample_empty.mean())                 # None
print("Stdev:", sample_empty.stdev())               # None
print("Within 10.0 ± 0.5:", sample_empty.within_tolerance(10.0, 0.5))  # None

print(sample_empty.__str__())
print('-'*20)
# %%
