print("Hello, World!");

message = 'Kunal\'s World';
print(message);

message = "Kunal's World";
print(message);

message1 = """Bobby's world was
good cartoon in 1990s"""
print(message1);

print(len(message));

print("1",message.upper());
print("2",message.lower());
print("3",message.title());
print("4",message.strip());
print("5",message.ljust(-10));
print("6",message.rjust(100));
print("7",message.center(100));

# print(help(str.ljust))

print("8",message.split());
print("9",message.split("|"));
print("10",message.split(" ")[0]);
print("11",message.split(" ")[1]);

# print("12",message.join(" "));
# print("13",message.join(" ")[0]);
# print("14",message.join(" ")[1]);

greeting = "Hi!";
name = "Kunal";
message = f"{greeting}, {name.upper()}! Welcome to the world of Python.";
print(message);

message = "Hi, {0}! Welcome to the world of Python.".format(name);
print(message);

message = "Hi, {0}! Welcome to the world of Python.".format(name.upper());
print(message);

message = "Hi, {0}! Welcome to the world of Python.".format(name.lower());
print(message);

print(dir(name))
print(help(str))