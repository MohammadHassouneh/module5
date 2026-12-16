#!/usr/bin/env python3

original_list=[2, 8, 9, 48, 8, 22, -12, 2]

new_set=set()

for x in original_list:
	if x > 5:
		new_set.add(x+2)
	
print(f"Original list: {original_list}")	
print(f"New set: {new_set}")	
	
		
