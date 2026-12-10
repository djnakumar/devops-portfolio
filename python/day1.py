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