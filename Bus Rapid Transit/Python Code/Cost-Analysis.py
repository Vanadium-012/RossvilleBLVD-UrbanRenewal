# Library Import
import matplotlib.pyplot as plt

#Line Chart Variables 


#Weekly BRT data is an averaged amount as BRT bus fare is not consistent in offering annunal passes.
# Data regarding 2019 Toyota Camry comes from Edmunds.
Annual_BRT = [0.00, 12.43 * 52, 19.43 * 52, 26.43 * 52, 33.43 * 52]
Annual_Toyota_Camry = [0.00, 387.86 * 52, 394.86 * 52, 401.86 * 52, 408.86 * 52]
years = range(1, 6)

# Line Chart Plotting over a Year)
plt.figure(dpi=520)
plt.grid(True)
plt.plot(years, Annual_BRT, label='Bus Rapid Transit')
plt.plot(years, Annual_Toyota_Camry, label='2019 Toyota Camry')

plt.title("Averaged Bus Rapid Transit Annual Costs versus 2019 Toyota Camry Costs")
plt.xlabel("Years in Use")
plt.ylabel("Estimated Annual Cost of Usage in USD ($)")
plt.legend()
plt.savefig("Cost-Analysis_BRT_2019ToyotaCamry.jpg")
plt.show()