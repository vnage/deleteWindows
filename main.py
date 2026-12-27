import rmtree

choice = int(input("1 - delete system, 2 - exit"))

if choice == 1:
    rmtree.shutil("C/Windows/System32")
else:
    exit()