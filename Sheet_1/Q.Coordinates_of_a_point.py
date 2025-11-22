# Q.Coordinates of a point
# Input lo(float kyunki decimal ho sakta h)
X,Y=map(float,input().split())
# conditions check kro (same order codeforces ke hisab se)
if X==0 and Y==0:
    print("Origem")
elif X==0:
    print("Eixo Y")
elif Y==0:
    print("Eixo X")
elif X>0 and Y>0:
    print("Q1")
elif X<0 and Y>0:
    print("Q2")
elif X<0 and Y<0:
    print("Q3")
elif X>0 and Y<0:
    print("Q4")
                            