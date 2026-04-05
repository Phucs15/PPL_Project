rule recyclable: material == "plastic" OR material == "metal" OR material == "paper"
rule organic: material == "organic"
rule hazardous: material == "hazardous"
rule premium_recyclable: material == "plastic" AND confidence >= 0.90

item "bottle" material "plastic" confidence 0.92
item "banana" material "organic" confidence 0.88
item "battery" material "hazardous" confidence 0.95
