## Data types

count = 4 # this is called a integer
cpu = 72.5 # this is called float
host = "web1" # string
is_up = True # boolean
print(type(count),type(host),type(cpu),type(is_up))

## **string method**

line = "ERROR db connection failed"
print(line.upper())
print(line.lower())
print(line.split())   # splits into a list of words
print(line.replace("ERROR","WARN"))
print(line.startswith("ERROR"))
print(len(line))
# use split() and startswith() constantly when reading logs.

## **list methods**

servers = ["web1","web2"]
servers.append("db1")
servers.remove("web1")
servers.sort()
print(servers, len(servers))
print("db1" in servers)

## **dict methods**

server = {"name": "web1", "cpu": 40}
server["cpu"] = 85                 # change a value
server["env"] = "prod"             # add a new key
print(server.get("memory", 0))     # safe lookup with a default
print(server.keys())
print(server.values())
for key, value in server.items():
    print(key, "=", value)


## Tuple & set

point = ("web1", 8080)        # tuple: fixed, cannot be changed
print(point[0], point[1])

hosts = {"web1", "web2", "web1"}   # set: no duplicates
print(hosts)

#A tuple is a list you can't modify. A set removes duplicates, which is handy for things like "unique IPs".

#input() and f-strings
#this script is for cpu high alert

name = input('server name: ')
cpu = int(input('CPU %: '))
print(f'{name} cpu is {cpu}%')
if cpu > 80:
    print('HIGH')
else: print('OK')