# Library Import
import matplotlib.pyplot as plt


# Scatterplot Variables
cities = ["Indianapolis", "Richmond", "Metz", "Istanbul", "Birmingham (USA)", "Dar Es Salaam", "Puebla (City)", "Cape Town", "Cleveland"]
colors= ['magenta', "black", "orange", "blue", "green", "teal", "coral", "purple", "navy"]
BRT_Funding_USD = [96330000, 65000000, 189431000, 23864400, 58000000, 198363177, 16643962, 987884983, 200000000]
Transit_Oriented_Development_Returns_USD = [1200000000, 1500000000, 6462940000, 226712940, 2500000000, 914290000, 4295304, 774337280, 9500000000]



#Creating Scatterplot and Legend
for i in range(len(cities)):
    plt.scatter(
        BRT_Funding_USD[i],
        Transit_Oriented_Development_Returns_USD[i],
        c=colors[i],
        s=float(100),
        label=cities[i]
    )

# Scatterplot Editing
plt.legend(title='Cities of Interest',  loc="upper right")
plt.title("Bus Rapid Transit Funding & Transit-Oriented Development Correlation")
plt.xlabel("Bus Rapid Transit (BRT) Funding in USD (Millions)")
plt.ylabel("Transit-Oriented Development Returns in USD (Billions)")

plt.tight_layout,
plt.savefig('BRT-TOD Correlation_Scatter.png', dpi=390)
plt.show()