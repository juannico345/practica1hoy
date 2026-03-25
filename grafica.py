import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

df = pd.read_csv("andro.csv")

fig , ax = plt.subplots()

ax.scatter(df["RA_ICRS"],df["DE_ICRS"],s = 1, alpha = 0.7, color = "blue")

ax.invert_xaxis()

plt.show()
