#solar power energy production by a panel
#kW
energyPerPanelKW = .460
hoursPerYear = 365*24
#Convert Energy to kWh
energyPerPanelKWH = energyPerPanelKW * hoursPerYear

populationTotal = 6012561

#kWh
perCapitaEnergyKWH = 10762

totalEnergyNeed = populationTotal * perCapitaEnergyKWH

#meters
solarPanelWidth = 1.1
solarPanelHeight = 1.8

#m^2
solarPanelArea = solarPanelWidth * solarPanelHeight
solarPanelAreaKM = solarPanelArea / 100000

#km
coloradoWidth = 612
#km
coloradoHeight = 451

#km^2
coloradoArea = coloradoWidth * coloradoHeight


#Options to limit the amount of energy per grid square
capacityLimits = [1, 5, 10]


#Capture grid values for criteria. Calculate a final weight. Multiply weight by energy per panel and calculate
gridCols = 100
gridRows = 100
numGrids = gridCols * gridRows

weightGrid = [[0 for _ in range(gridCols)] for _ in range(gridRows)]

#The amount of space in km^2 that a grid occupies
gridArea = coloradoArea / numGrids
finalSolarPanelArea = 0

maxGridWeight = 0

usedGrids = []
#for items in grid. greedily select highest weights and provide an expected power draw for placing pannels up to the
#capacity limit. When the amount of power generated is greater than or equal to the totalEnergyNeeded, stop the calculation
#end result should capture where the panels were place and the total amount of surface area required to meet the need.
for r in range(gridRows):
    if energyExpectation >= totalEnergyNeed:
        break
    for c in range(gridCols):
        if (r, c) not in usedGrids:
            usedGrids.append((r, c))
            energyExpectation = weightGrid[r][c] * energyPerPanelKWH
            finalSolarPanelArea += gridArea

        if energyExpectation >= totalEnergyNeed:
            break

#Fit in the distance constraint somehow. Maybe two dueling goals to minimize num panels by selecting the most ideal solutions
#and to minimize the distance to large population centers (calculate power need of a large population center - per capita x population)
#mimimize the distance between that mimimum amount of power and the locations where it exists


#create code to look at the values in each grid and assign a value between 0 and 1

panelsInSolution = finalSolarPanelArea / solarPanelAreaKM

print("The grid spaces in the solution:")
print(usedGrids)

print("The number of solar panels in the solution:")
print(panelsInSolution)

print("The amount of area occupied by the solar panels:")
print(solarPanelAreaKM)
