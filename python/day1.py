##in this exercise, we will learn basics such as variables, lists with for loop, dictionary(dicts),functions.
##along with brackets purpose & where we will use.
## () - this is called parentheses used for calling functions, grouping for ex: print("hi"), is_high(90)
## [] - this called square brackets used for lists & picking items for ex: ["web1", "web2"], server["cpu"]
## {} - curely braces used for dicts (label: value), and f"" text, & {"name": "web1", "cpu": 40}, f"{name}"

## exercise for all the basic 5 learned about used in below script:

name = "Jitendra"
role = "DevOps learner"
print(f"{name} is a {role}")

servers = ["web1", "web2", "db1"]
for s in servers:
    print("checking", s)

server = {"name": "web1", "cpu": 40}
print(server["cpu"])

def is_high(cpu):
    return cpu > 80

print(is_high(90), is_high(40))

## exercise used for list action & use of brackets.

servers = ["web1", "web2", "db1"]
print(servers[-2])
print(len(servers))
server = {"name": "web1", "cpu": 40}
print(server["name"])

## exercise for Slices pick part of a list with [start:stop]

servers = ["web1","web2","db1","cache1"]
print(servers[0:2])
print(servers[1:])
print(servers[:3])