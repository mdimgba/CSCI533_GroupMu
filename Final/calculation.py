import grid_parser
import math
#print(grid_parser.pop_data)
#print(grid_parser.sun_data)
#print(grid_parser.eco_data)


def useful_distance_formula(pop_array, weighting_factor, location_row, location_col):
    total_distance = 0
    for city in pop_array:
        total_distance = math.dist((location_row, location_col), (city[0], city[1])) * (city[2]/weighting_factor)

    return total_distance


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
gridCapacityLimits = [.01, .05, .10]
limit = gridCapacityLimits[2]


#Capture grid values for criteria. Calculate a final weight. Multiply weight by energy per panel and calculate
gridCols = 100
gridRows = 100
numGrids = gridCols * gridRows

weightGrid = [[0 for _ in range(gridCols)] for _ in range(gridRows)]
weightGrid = grid_parser.sun_data

popData = grid_parser.popDataCenters
popMax = popData[0][2]

#The amount of space in km^2 that a grid occupies
gridArea = coloradoArea / numGrids

finalSolarPanelArea = 0

maxGridWeight = 0.0
maxGridWeightRow = 0
maxGridWeightCol = 0

usedGrids = []
energyExpectation = 0.0
#for items in grid. greedily select highest weights and provide an expected power draw for placing pannels up to the
#capacity limit. When the amount of power generated is greater than or equal to the totalEnergyNeeded, stop the calculation
#end result should capture where the panels were place and the total amount of surface area required to meet the need.
print("Energy need: " + str(totalEnergyNeed))

''' Original Solution '''
while energyExpectation < totalEnergyNeed:
    for r in range(gridRows):
        for c in range(gridCols):
            if (r, c) not in usedGrids:
                #Will need to consider the distance constraint. If two values have the same value but one is closer than it wins
                #Euclidean distance between grids [grid weights greater than or equal to and distance is less than stored dist
                if weightGrid[r][c] > maxGridWeight:
                    maxGridWeightCol = c
                    maxGridWeightRow = r
                    maxGridWeight = weightGrid[r][c]
    if maxGridWeight > 0.0:
        usedGrids.append((maxGridWeightRow, maxGridWeightCol))

        numPanelsInGrid = math.ceil((gridArea * limit) / solarPanelAreaKM)
        energyExpectation += weightGrid[maxGridWeightRow][maxGridWeightCol] * energyPerPanelKWH * numPanelsInGrid
        finalSolarPanelArea += gridArea * limit

        maxGridWeight = 0
        maxGridWeightRow = 0
        maxGridWeightCol = 0
    else:
        print("Error searching grid for best option")
        break

regionalEnergyNeed = 0
localEnergyExpectation = 0
maxGridWeight = 0.0
maxGridWeightRow = 0
maxGridWeightCol = 0
print("Grid spaces before adding local:")
print(usedGrids)
print(len(usedGrids))

''' Region based add-on'''
for center in popData:
    regionalEnergyNeed = center[2] * perCapitaEnergyKWH
    lowDist = 10000.0
    localEnergyExpectation = 0

    while localEnergyExpectation < regionalEnergyNeed:
        for r in range(gridRows):
            for c in range(gridCols):
                if (r, c) not in usedGrids:
                    # Will need to consider the distance constraint. If two values have the same value but one is closer than it wins
                    # Euclidean distance between grids [grid weights greater than or equal to and distance is less than stored dist
                    if weightGrid[r][c] > maxGridWeight and math.dist((r, c), (center[0], center[1])) < lowDist:
                        maxGridWeightCol = c
                        maxGridWeightRow = r
                        maxGridWeight = weightGrid[r][c]
                        lowDist = math.dist((r, c), (center[0], center[1]))

        if maxGridWeight > 0:
            usedGrids.append((maxGridWeightRow, maxGridWeightCol))

            numPanelsInGrid = math.ceil((gridArea * limit) / solarPanelAreaKM)
            localEnergyExpectation += weightGrid[maxGridWeightRow][maxGridWeightCol] * energyPerPanelKWH * numPanelsInGrid
            finalSolarPanelArea += gridArea * limit
            energyExpectation += weightGrid[maxGridWeightRow][maxGridWeightCol] * energyPerPanelKWH * numPanelsInGrid

            maxGridWeight = 0
            maxGridWeightRow = 0
            maxGridWeightCol = 0
            lowDist = 10000.0
        else:
            print("Error searching grid for best option")
            break

nextTrialEnergy = 0
leastUsefulLocation = (-1, -1)

usefulDistance = 0
currentUsefulDistance = 0

print("Grid spaces before pruning:")
print(usedGrids)
print(len(usedGrids))
print("Energy before pruning")
print(energyExpectation)

while energyExpectation > totalEnergyNeed:
    for location in usedGrids:
        currentUsefulDistance = useful_distance_formula(popData, popMax, location[0], location[1])
        if currentUsefulDistance > usefulDistance:
            leastUsefulLocation = location
            usefulDistance = currentUsefulDistance

    nextTrialEnergy = energyExpectation - (weightGrid[leastUsefulLocation[0]][leastUsefulLocation[1]] * energyPerPanelKWH * numPanelsInGrid)
    if nextTrialEnergy < totalEnergyNeed:
        print("Would fall below energy needs:")
        break
    else:
        if leastUsefulLocation in usedGrids:
            energyExpectation = nextTrialEnergy
            usedGrids.remove(leastUsefulLocation)

            leastUsefulLocation = (-1, -1)
            usefulDistance = 0
            currentUsefulDistance = 0
        else:
            print("Dupe location")
            break

print("Energy after pruning")
print(energyExpectation)

#Fit in the distance constraint somehow. Maybe two dueling goals to minimize num panels by selecting the most ideal solutions
#and to minimize the distance to large population centers (calculate power need of a large population center - per capita x population)
#mimimize the distance between that mimimum amount of power and the locations where it exists


#create code to look at the values in each grid and assign a value between 0 and 1

panelsInSolution = math.ceil(finalSolarPanelArea / solarPanelAreaKM)

print("The grid spaces in the solution:")
print(usedGrids)
print(len(usedGrids))

print("The number of solar panels in the solution:")
print(panelsInSolution)

print("The amount of area occupied by the solar panels in km:")
print(finalSolarPanelArea)

print("Grid space constraint:")
print(limit)

totalWeightedDistance = 0
for g in usedGrids:
    totalWeightedDistance += useful_distance_formula(popData, popMax, g[0], g[1])

print("The Total Weighted Distance Between Population centers and power generation sites is:")
print(totalWeightedDistance)

ecoCostWeight = 0
vegetationWeight = 0
terrainWeight = 0
for g in usedGrids:
    eco = grid_parser.eco_data[g[0]][g[1]]
    vegetationWeight += 0.1*eco[0]
    terrainWeight += 0.1*eco[1]

print("Vegetation Weight:")
print(vegetationWeight)
print("Terrain Weight:")
print(terrainWeight)

ecoCostWeight = (0.4*vegetationWeight + 0.6*terrainWeight) / len(usedGrids)
print("Total Eco Weight Cost:")
print(ecoCostWeight)

#USD Cost. Does not account for bulk rates
perPanelCost = 220

finalSolarPanelCost = ((panelsInSolution)*perPanelCost)/(0.5+(ecoCostWeight*0.5))
print("Estimated USD price to install all solar panels:")
print(finalSolarPanelCost)
