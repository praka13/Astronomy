import pandas as pd
import matplotlib.pyplot as plt
import re 


data = {
    'Star': [
        'Sun', 'Sirius', 'Rigil Kent', 'Arcturus', 'Vega', 'Capella', 'Procyon',
        'Achernar', 'Betelgeuse', 'Hadar', 'Acrux', 'Altair', 'Aldebaran',
        'Antares', 'Spica', 'Pollux', 'Fomalhaut', 'Mimosa', 'Regulus',
        'Adhara', 'Canopus', 'Gacrux', 'Shaula', 'Rigel', 'Deneb'
    ],
    'Absolute Magnitude': [
        4.83, 1.43, 4.36, -0.31, 0.6, -0.54, 2.64, -2.69, -5.5, -4.82,
        -3.63, 2.21, -0.69, -5.24, -3.45, 1.06, 1.73, -3.41, -0.53,
        -3.97, -5.92, -0.53, -4.58, -6.96, -6.92
    ],
    'Spectral Type': [
        'G3', 'A0', 'G2', 'K1.5', 'A0', 'G3', 'F5', 'B6', 'M1', 'B1',
        'B0.5', 'A7', 'K5', 'M1.5', 'B1', 'K0', 'A4', 'B1', 'B8',
        'B1.5', 'A9', 'M3.5', 'B2', 'B8', 'A2'
    ],
    'Constellation': [
        'Libra', 'Canis Major', 'Centaurus', 'Boötes', 'Lyra', 'Auriga',
        'Canis Minor', 'Eridanus', 'Orion', 'Centaurus', 'Crux', 'Aquila',
        'Taurus', 'Scorpius', 'Virgo', 'Gemini', 'Piscis Austrinus', 'Crux',
        'Leo', 'Canis Major', 'Carina', 'Crux', 'Scorpius', 'Orion', 'Cygnus'
    ]
}
df = pd.DataFrame(data)
spectral_map = {'O': 0, 'B': 1, 'A': 2, 'F': 3, 'G': 4, 'K': 5, 'M': 6}

def convert_spectral_type(st):
  
    match = re.match(r'([OBAFGKM])([\d\.]+)', st)
    if match:
        letter = match.group(1)
        subclass = float(match.group(2))
        
 
        return spectral_map[letter] + (subclass / 10.0)
    return None 

df['Spectral Numeric'] = df['Spectral Type'].apply(convert_spectral_type)


plt.figure(figsize=(12, 9)) 
plt.scatter(df['Spectral Numeric'], df['Absolute Magnitude'])


plt.title('Hertzsprung-Russell Diagram', fontsize=16)
plt.xlabel('Spectral Type', fontsize=12)
plt.ylabel('Absolute Magnitude', fontsize=12)


plt.gca().invert_yaxis()


x_tick_locations = list(spectral_map.values())
x_tick_labels = list(spectral_map.keys())
plt.xticks(ticks=x_tick_locations, labels=x_tick_labels)


plt.grid(True, linestyle='--', alpha=0.5)


for i, row in df.iterrows():
    plt.text(row['Spectral Numeric'] + 0.05,  
             row['Absolute Magnitude'],     
             row['Star'],                   
             fontsize=9)


plt.tight_layout()
plt.show()