# Library Import
import matplotlib.pyplot as plt
import pandas as pd

#DataFrame Creation via pandas
df = pd.read_csv(
"Bus Rapid Transit-Private Investment_Correlations.csv", 
usecols=["City", "BRT Funding Amount (In Millions, USD)", "Transit-Oriented Development Returns (In Millions, USD)"])

#Scatterplot Creation
x = "BRT Funding Amount (In Millions, USD)"
y = "Transit-Oriented Development Returns (In Millions, USD)"

fig, ax = plt.subplots(figsize=(10, 8))

for city_name, city_data in df.groupby("City"): 
    plt.scatter(city_data[x], city_data[y], label=city_name)

#Scatterplot Editing
plt.legend(title='Cities of Interest', loc="upper right")
plt.title("Bus Rapid Transit Funding & Transit-Oriented Development Correlation")
plt.xlabel("Bus Rapid Transit (BRT) Funding in Millions")
plt.ylabel("Transit-Oriented Development Returns in Millions (USD)")


ax.tick_params(axis="x",labelrotation=0)
fig.tight_layout()

plt.savefig('BRT-TransitCorrelation.jpg', dpi=520)
plt.show()



