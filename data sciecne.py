import numpy as np
data_type=[('name','S15'),('class',int),('height',float)]
students_details=[('Devaharsha',12,45.5),('anaya',11,43.5),('jumana',13,43.8)]
students=np.array(students_details,dtype=data_type)
print("Original array:")
print(students)
print("Sort by height")
print(np.sort(students,order='height'))