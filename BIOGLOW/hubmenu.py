from pybricks.tools import hub_menu, wait

# Select a run using single numbers 1 to 7
selected = hub_menu("1", "2", "3", "4", "5", "6", "7")

# Small pause so your finger is off the center button before the robot moves
wait(300)

if selected == "1":
    import run_1_humongous
elif selected == "2":
    import run2
elif selected == "3":
    import fliptherock
elif selected == "4":
    import explodingseeds
elif selected == "5":
    import tangled_run6
elif selected == "6":
    import reachingroots_possibly_run8
elif selected == "7":
    import drone
