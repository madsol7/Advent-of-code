
# pattern = "roygbv"

program = "vyovgovvvvoyggryoorvgovggoovovvyrvyoooyvorygogorooovrygyvovyvyvyroyovyoyvyorggyygyryoryyvgoooyoovyygvvorvvovgrvrvyoyroogooyyvygyvrvvgvvyvvyvvvvyroyvrooyyvoooogoyrogvrrrryryyyoygvvyoryvvvvoroyooygyogvvoyrvgryyoooryvyyvvvyogovyovovrrrvoyvogovgoovvgvrroooovyyvryyyvvgyogvrovygyyrvrvgvoyovgvvovrgoooooyyoooyvvovvyryoovoyvgvgrgvrvyorrvovogvrrovyooovyyyyorgygroyggrovgvyyoovoyooorgoryvryvyyvrgygyoyyyogryygoyoyoyoyovogyoyvyyoovvogyrovygooyooyrvvyoyoyvogvorvyrvvvgovryrvvgyryooooyovoyoyvyvoygvrygoovvryyrovvyoyyygvvoyvyygvrygrrvyvvoryoyovvvoygvrogovoovgvvvrrygvvooryrvovrvorvoyvovvgvvrryvyryoygvoryvyyvyvyyygyogvogvyyggyryyvvovoorgrryyvoyryvvvrgyrovooyrvovooygvooyvyvyyvgvvorvyvrgvoorroyyryvygorvyrooygvrvrorrvrvoyyorovyoyyyvyvogvvrygvvrvgyvrgoyvorvvovoyorroorgovyovvyyvooyoroyovvyoogyyoyryygyvvvooyyoovyrgggggvgryyvvvvoovyvoryggvyvrvovygrvvvovyoyyroyoovovyoogvroyyovyovvyyoyogyvyrvyvroovovoyooyyvvyrvorvyyyovovvoorvoryyrorgyorogryyovyvyyryvvgogoooooovorvoyyvgyoyoyvvgyoyoyygvyyogrgvryvovyyvygooorryyvyyroygoo"

# position = 0
# total_distance = 0

# for instruction in program:
#     distance = (pattern.index(instruction) - position) % 6

#     if distance == 0:
#         distance = 6

#     total_distance += distance
#     position = (position + distance) % 6

# print(total_distance)


pattern = "roygbv"

# Turn the program into a list
remaining = list(program)

position = 0
total_distance = 0

# Keep going until all instructions have been used
while remaining:

    best_instruction = None
    best_distance = 0

    # Check which available colour moves us furthest
    for instruction in "roygbv":

        if instruction in remaining:

            distance = (pattern.index(instruction) - position) % 6

            if distance == 0:
                distance = 6

            if distance > best_distance:
                best_distance = distance
                best_instruction = instruction

    # Use the best instruction
    remaining.remove(best_instruction)

    # Update the total and robot position
    total_distance += best_distance
    position = pattern.index(best_instruction)

print(total_distance)












#--- Day 2: Fulminating Farmland ---
# You ride the train to its first stop: a large farm surrounded by fields. The Elves explain that you're not actually here for anything the farm grows; apparently, this farm also collects thunder from passing storms. This explains the surprisingly rumbly crates being loaded onto the train.

# In an attempt to distance yourself from the noise, you take a walk and explore some of the farm. After a few minutes, you come across some Elves tinkering with an interesting-looking robot.

# From a brief conversation, you learn that the robot's job is to follow a long series of colorful waypoints, automatically watering, fertilizing, and weeding as it travels. The Elves are trying to figure out how far the robot's current program will take it.

# The waypoints appear in a repeating pattern of six colors: red (r), orange (o), yellow (y), green (g), blue (b), and violet (v). The robot starts at a red waypoint. So, the first few waypoints look like this:

# roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv...
# The robot has a program (your puzzle input) which tells it which color of waypoint to go to next. The robot always goes to the very next waypoint of the indicated color. So, if the robot were at a red waypoint, an instruction of o would cause it to travel a distance of 1 (to the waypoint directly in front of it), while an instruction of r would cause it to travel a distance of 6 before it found the next red waypoint.

# For example, using ^ to mark the robot's current position, suppose the robot had a program of obbvb:

# roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv
# ^ initial robot position

# roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv
#  ^ robot travels distance 1 to next orange waypoint

# roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv
#     ^ robot travels distance 3 to next blue waypoint

# roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv
#           ^ robot travels distance 6 to next blue waypoint

# roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv
#            ^ robot travels distance 1 to next violet waypoint

# roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv
#                 ^ robot travels distance 5 to next blue waypoint
# After these instructions, the robot has traveled a total distance of 16.

# Here are a few more examples:

# A robot with program roygbv would travel a total distance of 11.
# A robot with program vbgyor would travel a total distance of 30.
# A robot with program vvvvvv would travel a total distance of 35.
# However, the robot's actual program is much longer. Starting at a red waypoint, what distance would the program cause the robot to travel?