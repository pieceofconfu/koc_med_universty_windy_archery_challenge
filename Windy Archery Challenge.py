import math
import random

NUM_ROUNDS = 1
SHOTS_PER_ROUND = 2
MAX_COORD = 10
wind_deviation = 3
BULLSEYE_DIST = 0
INNER_RING_DIST = 5
OUTER_RING_DIST = 10
BULLSEYE_POINTS = 25
INNER_RING_POINTS = 10
OUTER_RING_POINTS = 5
MISS_POINTS = 0

def get_aim_input(max_coord):
    aim_x = int(input("Enter Aim X (-10 to 10):"))
    if aim_x < -max_coord or aim_x> max_coord:
        print("Input out of range (-10 to 10). Try again.")
        aim_x = int(input("Enter Aim X (-10 to 10):"))
        if aim_x <-max_coord:
            print("Input out of range again. Aim X penalized to -10.")
            aim_x = -10
        elif aim_x > max_coord:
            print("Input out of range again. Aim X penalized to 10.")
            aim_x = 10
    
    aim_y = int(input("Enter Aim Y (-10 to 10):"))
    if aim_y < -max_coord or aim_y> max_coord:
        print("Input out of range (-10 to 10). Try again.")
        aim_y = int(input("Enter Aim X (-10 to 10):"))
        if aim_y <-max_coord:
            print("Input out of range again. Aim X penalized to -10.")
            aim_y = -10
        elif aim_y > max_coord:
            print("Input out of range again. Aim X penalized to 10.")
            aim_y = 10
    return aim_x, aim_y
    
def calculate_score(x,y):
    if x>MAX_COORD or x<-MAX_COORD or y>MAX_COORD or y<-MAX_COORD:
        print("Hit at", (x, y) ,"is not on the board. Score: 0")
        score = 0
        return score
    else:
        distance = abs(x) + abs(y)
        if distance == 0:
            score = 25
        elif distance <= 5:
            score = 10
        elif distance <=10:
            score = 5
        else:
            score = 0
        print("Hit at", (x, y),".", "Distance:", distance,".", "Score:", score,".")
    return score     

def main():
    
    print("Welcome to Windy Archery Challenge!")
    print("Compete for 1 round, 2 shots.")
    print("Enter your aim coordinates (X, Y) for each shot.\n")
    
    score_p = 0
    score_c = 0
    random.seed(random.randint(0, 100))
    for i in range(SHOTS_PER_ROUND):
        print("--shot",i+1,"-\n")
        print(">>> Your Turn <<<")       
        aim_x, aim_y = get_aim_input(MAX_COORD)
        deviation_x =random.randint(-3,3)
        deviation_y = random.randint(-3,3)
        hit_x = aim_x + deviation_x
        hit_y = aim_y + deviation_y
        score_rp= calculate_score(hit_x, hit_y)
        score_p = score_rp+ score_p
        print("Hit at",(hit_x,hit_y) ,"is not on the board. Score:", score_rp)
        print("Your current total score:", score_p)
        print(">>> Computer's Turn <<<")
        aim_x_comp = random.randint(-MAX_COORD, MAX_COORD)
        aim_y_comp = random.randint(-MAX_COORD, MAX_COORD)
        hit_x_comp = aim_x_comp + deviation_x
        hit_y_comp = aim_y_comp + deviation_y
        score_rc = calculate_score(hit_x_comp,hit_y_comp)
        score_c = score_rc + score_c
        print("Hit at",(hit_x,hit_y) ,"is not on the board. Score:", score_rc)
        print("Computer's current total score:", score_c)
    print("Final Score: You ", score_p, "- Computer ", score_c)
    if score_c < score_p:
        print("Congratulations! You win!")
    elif score_p == score_c:
        print("It's a tie!") 
    else:
        print("You Lost!")
        
main()