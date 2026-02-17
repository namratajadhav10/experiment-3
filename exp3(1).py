# program for pattern for n rows
"""
Created on Tue Feb 17 12:19:23 2026

@author: namrata jadhav
"""

n=int(input("Enter number of rows:"))
for i in range(1,n+1):
    for j in range (1,i+1):
        print(j,end="")
    print()