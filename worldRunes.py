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
