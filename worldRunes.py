import os
import itertools
Bilgewater = {'Illaoi': 1, 'Twisted Fate': 2, 'Gangplank': 3, 'Nautilus': 3, 'Miss Fortune': 4, 'Graves': 2, 'Tahm Kench': 5, 'Fizz': 4}
Demacia = {'Garen': 4, 'Lux': 4, 'Jarvan IV': 1, 'Sona': 1, 'Poppy': 2, 'Vayne': 3, 'Xin Zhao': 2}
Freljord = {'Ashe': 2, 'Lissandra': 4, 'Sejuani': 3, 'Anivia': 1, 'Volibear': 5, 'Tryndamere': 2, 'Braum': 4}
Ionia = {'Shen': 1, 'Jhin': 1, 'Yasuo': 2, 'Xin Zhao': 3, 'Ahri': 3, 'Kennen' : 3, 'Wukong': 4, 'Yunara' : 4, 'Sett': 5}
Ixtal = {'Qiyana': 1, 'Neeko': 2, 'Milio': 3}
Noxus = {'Darius': 3, 'Briar': 1, 'Swain': 4, 'Sion': 2, 'Draven': 3, 'Leblanc': 3, 'Ambessa': 4}
Piltover = {'Caitlyn': 1, 'Vi': 2, 'Loris': 3, 'Seraphine': 4}
Void = {'Kogmaw': 1, 'ChoGath': 2, 'Malzahar': 3, 'Reksai': 2, 'Chogath': 2, 'Belveth': 4}
Yordle = {'Lulu': 1, 'Teemo': 2, 'Tristana': 2, 'Poppy': 2, 'Kennen': 3, 'Fizz': 4}
Zaun = {'Blitzcrank': 1, 'Jinx': 3, 'Vi': 2, 'Mundo': 3, 'Ekko': 2}
Targon = {'Targon': 1}

traitActivated = { 'Bilgewater': 3, 'Demacia': 3, 'Freljord': 3, 'Ionia': 3, 'Ixtal': 3, 'Noxus': 3, 'Piltover': 2, 'Void': 2, 'Yordle': 2, 'Zaun': 3}

traitScanner = {'0': 'Bilgewater', '1': 'Demacia', '2': 'Freljord', '3': 'Ionia', '4': 'Ixtal','5': 'Noxus', '6': 'Piltover', '7': 'Void', '8': 'Yordle', '9': 'Zaun'}

def getRegionUnits(region):
    regionMap = {'Bilgewater': Bilgewater, 'Demacia': Demacia, 'Freljord': Freljord, 'Ionia': Ionia, 'Ixtal': Ixtal, 'Noxus': Noxus, 'Piltover': Piltover, 'Void': Void, 'Yordle': Yordle, 'Zaun': Zaun, 'Targon': Targon}
    return regionMap.get[region, {}]

def traitBenchmark(units, targetTraits):
    traitCounter = {}
    # Check how many units have each Trait
    for unit_name, unit_traits in units:
        for trait in unit_traits:
            traitCounter[trait] = traitCounter.get(trait, 0) + 1
    
    # Check each required trait
    for trait in targetTraits:
        if trait == 'Targon':
            if trait not in traitCounter:
                return False
        elif traitCounter.get(trait, 0) < traitActivated[trait]:
            return False
    
    return True

def findMinUnits(selectedTraits):
    print(f"\nSelected traits: {selectedTraits}")
    
    # We need 4 total traits: 2 selected + 1 optimal + Targon
    allTraits = ['Bilgewater', 'Demacia', 'Freljord', 'Ionia', 'Ixtal', 
                 'Noxus', 'Piltover', 'Void', 'Yordle', 'Zaun']
    
    # Remove selected traits from possible choices for 3rd trait
    possibleTraits = [trait for trait in allTraits if trait not in selectedTraits]
    
    bestSolutions = []
    minUnits = float('inf')
    
    # Try each possible third trait
    for thirdTrait in possibleTraits:
        targetTraits = selectedTraits + [thirdTrait, 'Targon']
        
        # Get all units from target traits
        unitToTraits = {}
        
        for trait in targetTraits:
            traitUnits = getRegionUnits(trait)
            for unitName, cost in traitUnits.items():
                if unitName not in unitToTraits:
                    unitToTraits[unitName] = []
                unitToTraits[unitName].append(trait)
        
        # Convert to list for processing
        unitsList = [(unit, traits) for unit, traits in unitToTraits.items()]
        
        # Try different team sizes (1 to 6 units)
        for teamSize in range(1, 7):
            if teamSize >= minUnits:
                break
                
            # Generate all combinations of this team size
            for combo in itertools.combinations(unitsList, teamSize):
                if traitBenchmark(combo, targetTraits):
                    # Calculate total cost
                    totalCost = 0
                    unitNames = []
                    for unit, _ in combo:
                        # Find the unit's cost from any of its traits
                        for trait in unitToTraits[unit]:
                            traitDict = getRegionUnits(trait)
                            if unit in traitDict:
                                totalCost += traitDict[unit]
                                break
                        unitNames.append(unit)
                    
                    solution = {
                        'units': unitNames,
                        'totalUnits': teamSize,
                        'totalCost': totalCost,
                        'traits': targetTraits,
                        'thirdTrait': thirdTrait
                    }
                    
                    if teamSize < minUnits:
                        minUnits = teamSize
                        bestSolutions = [solution]
                    elif teamSize == minUnits:
                        bestSolutions.append(solution)
    
    # Sort solutions by total cost (cheapest first), then by number of units
    bestSolutions.sort(key=lambda x: (x['totalCost'], x['totalUnits']))
    
    return bestSolutions