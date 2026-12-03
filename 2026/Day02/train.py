#!/usr/bin/python3

import re
import sys
import itertools
import math

wp="roygbv"

sys.setrecursionlimit(150000)

program = []
f = open( sys.argv[1], "r" )
for line in f.readlines():
	line=line.strip()
	program.extend( line )

print(program)

# Init the distances
distances = {}
wp2 = wp+wp
for a in range(len(wp)):
	wp_tmp = wp2[a+1:]
	for b in range(len(wp_tmp)):

		arrete = wp[a]+wp_tmp[b]
		if arrete not in distances.keys():
			distances[arrete] = b+1

print(distances)

# Part 1
position = "r"
result_a = 0
for i in program:
	result_a += distances[ position+i ]
	position = i

print("Result:", result_a)

print( """
A robot with program roygbv would travel a total distance of 11.
A robot with program vbgyor would travel a total distance of 30.
A robot with program vvvvvv would travel a total distance of 35.
"""
)



# Part 2

position = "r"
result_b = 0
while len(program) > 0:
	farthest = ("X", -1)
	for i in program:
		if distances[ position+i ] > farthest[1]:
			farthest=(i, distances[ position+i ])

	program.remove(farthest[0])

	result_b += farthest[1]
	position = farthest[0]

print("Result:", result_b)

print( """
The program vrvbvg could be rearranged into rvvvbg, a total distance of 33.
The program groovyyoyo could be rearranged for a total distance of 55.
The program roygbvroygbvroygbv could be rearranged for a total distance of 103.
"""
)




