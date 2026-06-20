import pandas as pd
import matplotlib.pyplot as plt
july = pd.DataFrame({
    'Day': ['Monday', 'Tuesday', 'Wednesday', 'Thursday',
            'Friday', 'Saturday', 'Sunday'],
    'New Births': [12, 15, 11, 9, 1, 9, 21]
})
august = pd.DataFrame({
    'Day': ['Monday', 'Tuesday', 'Wednesday', 'Thursday',
            'Friday', 'Saturday', 'Sunday'],
    'New Births': [17, 5, 2, 11, 1, 8, 29]
})
plt.bar(july['Day'], july['New Births'],
        color='blue', width=0.5, edgecolor='black')
plt.title('July Birth Rate')
plt.show()
plt.bar(august['Day'], august['New Births'],
        color='green', width=0.5, edgecolor='red')
plt.title('August Birth Rate')
plt.show()
plt.bar(july['Day'], july['New Births'],
        color='blue', width=0.4, label='July')
plt.bar(august['Day'], august['New Births'],
        color='green', width=0.2, label='August')
plt.title('July vs August Birth Rate')
plt.legend()
plt.show()