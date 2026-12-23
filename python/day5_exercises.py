##5 exercises to perform based on python learnings

Filter a list

cpu_values = [45, 92, 78, 85, 60]: print only the values above 80.

cpu_values = [45, 92, 78, 85, 60]
for cpu in cpu_values:
    if cpu > 80:
        print(cpu)

Highest value in a dict

servers = {"web1": 45, "web2": 92, "db1": 78}: print the name of the server with the highest CPU.

servers = {"web1": 45, "web2": 92, "db1": 78}

highest_server = max(servers, key=servers.get)
print(highest_server)

add these lines to get name & cpu utilization both

print("Server:", highest_server)
print("CPU Usage:", servers[highest_server])

Function with three outcomes

Write status(cpu): return "HIGH" if above 80, "OK" if 50 to 80, "LOW" if below 50.

def status(cpu):
    if cpu > 80:
        return "HIGH"
    elif cpu >= 50:
        return "MODERATE"
    else:
        return "LOW"

print(status(99))
print(status(66))
print(status(22))



Count occurrences

hosts = ["web1", "web2", "web1", "db1", "web1"]: count how many times "web1" appears.

hosts = ["web1", "web2", "web1", "db1", "web1"]
count = hosts.count("web1")
print(count)


or

hosts = ["web1", "web2", "web1", "db1", "web1"]

count = 0

for host in hosts:
    if host == "web1":
        count += 1

print(count)


Split text into a list

text = "web1,web2,db1": turn it into a list and print each item, then print how many there are.

text = "web1,web2,db1"
hosts = text.split(",")
for host in hosts:
    print(host)


print("Total Hosts:", len(hosts))