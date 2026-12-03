#!/usr/bin/python3

import re
import sys
import itertools
import math

sys.setrecursionlimit(150000)

l = []
f = open( sys.argv[1], "r" )
for line in f.readlines():
	line=line.strip()

	i = int(line)

	l.append( i )

print(l)
print(len(l))

dico = {}

# Part 1

for position_a in range(len(l)):

	if l[position_a] in dico:
		continue

	compteur = 1
	for b in l[position_a+1:]:
		if l[position_a] == b:
			#print(position_a, b, "egal")
			compteur += 1
	
	dico[ l[position_a] ] = compteur
	#print(dico)


lalistedesplusgrands = []

for i in range(3):
	leplusgrandcompteur = -1
	leplusgrandn = None
	for n, compteur in dico.items():
		if compteur > leplusgrandcompteur:
			leplusgrandcompteur = compteur
			leplusgrandn = n
		#print(n,compteur)

	#print(leplusgrandn,leplusgrandcompteur)
	lalistedesplusgrands.append( leplusgrandn )
	del dico[leplusgrandn]


print(lalistedesplusgrands)


resultat = lalistedesplusgrands[0] * lalistedesplusgrands[1] * lalistedesplusgrands[2]

print("Part1:", resultat)


dico = {}

# Part 2

for position_a in range(len(l)):

	if l[position_a] in dico:
		continue

	compteur = 1
	for b in l[position_a+1:]:
		if l[position_a] == b:
			#print(position_a, b, "egal")
			compteur += 1
	
	dico[ l[position_a] ] = compteur
	#print(dico)


lalistedespluspetits = []

for i in range(3):
	lepluspetitcompteur = 1000000000000000000000000000
	lepluspetitn = None
	for n, compteur in dico.items():
		if compteur < lepluspetitcompteur:
			lepluspetitcompteur = compteur
			lepluspetitn = n
		#print(n,compteur)

	#print(lepluspetitn,lepluspetitcompteur)
	lalistedespluspetits.append( lepluspetitn )
	del dico[lepluspetitn]


print(lalistedespluspetits)


resultat = lalistedespluspetits[0] * lalistedespluspetits[1] * lalistedespluspetits[2]

print("Part2:", resultat)
