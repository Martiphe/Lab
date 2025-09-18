from matplotlib import pyplot as plt

amount = int(input('Amount of compounds and control: '))

compound = []
name_of_compound = []
for i in range(amount):
    if i == 0:
        compound.append(input('Path to the file of control: '))
        name_of_compound.append('Контроль')
    else:
        compound.append(input(f'Path to compound No{i}: '))
        name_of_compound.append(input(f'Name of a compound No{i}: '))

all_potential_data = []
all_coordinate_data = []

for i in range(len(compound)):
    with open(compound[i]) as file:
        lines = file.readlines()

    potential_data = []
    coordinate_data = []

    for line in lines:
        columns = line.strip().split()
        print(columns)
        try:
            coordinate = float(columns[0])
            potential = float(columns[1])
            coordinate_data.append(coordinate)
            potential_data.append(potential)
        except (ValueError, IndexError):
            print(f"Skipped line: {line}")
            continue

    all_coordinate_data.append(coordinate_data)
    all_potential_data.append(potential_data)

plt.figure(figsize=(13, 20))
# plt.xlim(-3, 3)
# plt.yticks([0, 2000, 4000], fontsize=32)
# plt.xticks([-3, -1.5, 0, 1.5, 3], fontsize=32)
plt.tick_params(which='both', length=12, width=4)

ax = plt.gca()

ax.spines['bottom'].set_linewidth(4)
ax.spines['left'].set_linewidth(4)
ax.spines['top'].set_linewidth(0)
ax.spines['right'].set_linewidth(0)

print(all_coordinate_data)
print(all_potential_data)

for i in range(amount):
    ax.plot(all_coordinate_data[i], all_potential_data[i], '-', label=name_of_compound[i])

plt.legend(fontsize=32)
plt.show()
