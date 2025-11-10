import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

data = pd.read_csv('nilai_siswa.csv')

print("=== Informasi Dataset ===")
data.info()
print("\n=== 5 Data Pertama ===")
print(data.head())
print("\n=== Statistik Deskriptif ===")
print(data.describe())
print("\n=== Jumlah Data nilai per Mapel ===")


print("\n=== Statistik Nilai ===")
print("Rata-rata:", data['Nilai'].mean())
print("Median:", data['Nilai'].median())
print("Modus:", data['Nilai'].mode()[0])

print("\n=== Nilai Matematika ===")
print(data[data['Mapel'] == 'Matematika'])
# print("\n=== Nilai Bahasa Inggris ===")
# print(data[data['Mapel'] == 'Bahasa Inggris'])
# print("\n=== Nilai Bahasa Indonesia ===")
# print(data[data['Mapel'] == 'Bahasa Indonesia'])
# print("\n=== Nilai Produktif ===")
# print(data[data['Mapel'] == 'Produktif'])

# print("\n=== Nilai Maksimum & Minimum per Mapel ===")
# print(data.groupby('Mapel')['Nilai'].agg(['max', 'min']))

# rata = data.groupby('Mapel')['Nilai'].mean()
# rata.plot(kind='bar', color='skyblue')
# plt.title('Rata-Rata Nilai per Mapel')
# plt.xlabel('Mata Pelajaran')
# plt.ylabel('Nilai Rata-Rata')
# plt.show()

# sns.boxplot(x='Mapel', y='Nilai', data=data)
# plt.title('Sebaran Nilai per Mata Pelajaran')
# plt.show()