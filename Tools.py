tools = ['pen', 'hammer', 'lever']
tools_slice = tools[1:3] # ['hammer', 'lever']
tools_slice[0] = 'nail'
# Original list is unaltered:
print(tools) # ['pen', 'hammer', 'lever']
print(tools_slice)