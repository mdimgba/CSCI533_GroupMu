rows, cols = 100, 100

sun = "grids/sunlight_grid_100x100.txt"
sun_data = [[0 for _ in range(cols)] for _ in range(rows)]

eco = "grids/eco_grid_100x100.txt"
eco_data = [[0 for _ in range(cols)] for _ in range(rows)]

pop = "grids/population_grid_100x100.txt"
pop_data = [[0 for _ in range(cols)] for _ in range(rows)]

with open(sun, mode="r", encoding="utf-8") as file:
    for line in file:
        clean_line = line.strip()

        #skip empty lines
        if not clean_line:
            continue

        elements = clean_line.split(";")

        for element in elements:
            element_parts = element.split(",")
            if element_parts[0] and element_parts[1]:
                if(element_parts[2] != "NA"):
                    sun_data[int(element_parts[0])-1][int(element_parts[1])-1] = float(element_parts[2])

#print(sun_data)

with open(eco, mode="r", encoding="utf-8") as file:
    for line in file:
        clean_line = line.strip()

        #skip empty lines
        if not clean_line:
            continue

        elements = clean_line.split(";")

        for element in elements:
            element_parts = element.split(",")
            if element_parts[0] and element_parts[1]:
                if(element_parts[2] and element_parts[3]):
                    eco_data[int(element_parts[0])-1][int(element_parts[1])-1] = [int(element_parts[2]),
                                                                                  int(element_parts[3])]

#print(eco_data)

with open(pop, mode="r", encoding="utf-8") as file:
    for line in file:
        clean_line = line.strip()

        #skip empty lines
        if not clean_line:
            continue

        elements = clean_line.split(";")

        for element in elements:
            element_parts = element.split(",")
            if element_parts[0] and element_parts[1]:
                    pop_data[int(element_parts[0])-1][int(element_parts[1])-1] = int(element_parts[2])

#print(pop_data)
popDataCenters = []
''''''
for index, data in enumerate(pop_data):
    for subIndex, subdata in enumerate(data):
        if subdata > 0:
            #print(str(index) + ', ' + str(subIndex))
            #print(pop_data[index][subIndex])
            popDataCenters.append((index, subIndex, pop_data[index][subIndex]))


maxSolarScore = 20774.77
minSolarScore = 12945.79

for index, data in enumerate(sun_data):
    for subIndex, subdata in enumerate(data):
        if subdata > 0:
            sun_data[index][subIndex] = sun_data[index][subIndex] / maxSolarScore
            #print(str(index) + ', ' + str(subIndex))
            #print(sun_data[index][subIndex])

maxSolarWeight = sun_data[0][0]
minSolarWeight = sun_data[0][0]
for index, data in enumerate(sun_data):
    for subIndex, subdata in enumerate(data):
        if subdata > 0:
            if sun_data[index][subIndex] > maxSolarWeight:
                maxSolarWeight = sun_data[index][subIndex]
            if sun_data[index][subIndex] < minSolarWeight:
                minSolarWeight = sun_data[index][subIndex]

#print(maxSolarWeight)
#print(minSolarWeight)
#print(popDataCenters)
popDataCenters = sorted(popDataCenters, key=lambda x: x[2], reverse=True)
#print(popDataCenters)
#print(popDataCenters[0][2])
