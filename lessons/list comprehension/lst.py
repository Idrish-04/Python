language="python"
lst=[i for i in language]
print(lst)
#square of numbers
squares=[i**2 for i in range(1,11)]
print(squares)
#
squares=[(i,i**2) for i in range(1,11)]
print(squares)
#using if condition
even_squares=[i for i in range(1,11 )if i%2==0]
print(even_squares)
#flattening a list of lists
matrix=[[1,2,3],[4,5,6],[7,8,9]]
flat=[i for row in matrix for i in row]
print(flat)
#in normal loop
flat=[]
for row in matrix:
    for i in row:
        flat.append(i)
    
print(flat)