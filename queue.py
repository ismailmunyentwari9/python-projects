queue = [-1] * 10
HeadPointer = -1
TailPointer = -1


def Enqueue(NewValue):

    global HeadPointer, TailPointer, queue

    if TailPointer == 9:
        return False

    if HeadPointer == -1:
        HeadPointer = 0

    TailPointer += 1

    queue[TailPointer] = NewValue

    return True


# Testing our function
result = Enqueue(10)
result1 = Enqueue(20)
result2= Enqueue(30)
result3 = Enqueue(40)
result4 = Enqueue(50)
result5 = Enqueue(60)
result6 = Enqueue(70)
result7 = Enqueue(80)
result8 = Enqueue(90)
result9 = Enqueue(100)
result10 = Enqueue(110)

print("Insertion successful:", result,result1,result2,result3,result4,result5,result6,result7,result8,result9,result10)
print("Queue:", queue)
print("Head:", HeadPointer)
print("Tail:", TailPointer)