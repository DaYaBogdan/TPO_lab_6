matrixMassive = [[[0]], [[1]],
[[1,1,1,1], [2,2,2,2], [3,3,3,3]],
[[0,1,1,1], [1,1,1,1], [1,1,1,1]],
[[1,1,1,1], [2,2,2,2], [3,3,3,0]],
[[1,1,1,1], [1,0,1,1], [1,1,1,1]],
[[0,1,0,1], [0,0,0,1], [2,2,2,2]],
[[0,0,0,0], [0,0,0,0], [0,0,0,0]]]

stringMassive = ["asd asd adasda asd asasd",
"asd asd adasda asd asasd +",
"asf * asf af asf saf asffas",
"sfaf afas fa fsa asfa+++ ***"]

def matrixMethod(matrix : list) -> int:
    counter = len(matrix)
    for i in matrix:
        for j in i:
            if not j or j == 0:
                counter -= 1
                break
    return counter

def stringMethod(string : str) -> list:
    pluses = 0
    stars = 0

    for i in string:
        if i == "+":
            pluses += 1
        elif i == "*":
            stars += 1

    return [pluses, stars]

def fileMethod(fileRoot : str, target : str) -> list:
    
    listOfStrings = []

    for line in open(fileRoot, "r"):
        if line.find(target) > -1:
            listOfStrings.append(line)
    
    return listOfStrings

def matrixTestMethod():
    
    for matrix in matrixMassive:
        matrixMethod(matrix)

    return 0

def stringTestMethod():

    for line in stringMassive:
        stringMethod(line)

    return 0

def fileTestMethod():

    for i in range(3):
        fileMethod(f"File test {i + 1}.txt", "break")

    return 0

if __name__ == "__main__":  
    matrixTestMethod()
    stringTestMethod()
    fileTestMethod()