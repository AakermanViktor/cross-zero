field = [
    [' ', ' ', ' '],
    [' ', ' ', ' '],
    [' ', ' ', ' ']
]
gamer1='x'
gamer2='o'
game=True
def beautiful_field(x):
    print('    0    1   2')
    count=0
    for i,j in enumerate(x):
        new_j=' |  '.join(j)
        print(count,' ',new_j)
        count += 1
        if i<2:
            print('   ------------')
def gamer1_motion():
    print('игрок №1(x), введите координаты хода: ')
    i = int(input())
    j = int(input())
    if field[i][j] == ' ':
        field[i][j] = gamer1
    else:
        print('это место занято! введите другие координаты: ')
        gamer1_motion()
def gamer2_motion():
    print('игрок №2(o), введите координаты хода: ')
    i = int(input())
    j = int(input())
    if field[i][j] == ' ':
        field[i][j] = gamer2
    else:
        print('это место занято! введите другие координаты: ')
        gamer2_motion()
while game:
    print(beautiful_field(field))
    if ((field[0][0] == field[0][1] == field[0][2] =='x') or (field[1][0] == field[1][1] == field[1][2] =='x')
    or (field[2][0] == field[2][1] == field[2][2] =='x')
    or (field[0][0] == field[1][0] == field[2][0] =='x')
    or (field[0][1] == field[1][1] == field[2][1]=='x')
    or (field[0][2] == field[1][2] == field[2][2] =='x')
    or (field[0][0] == field[1][1] == field[2][2] =='x')
    or (field[0][2] == field[1][1] == field[2][0] =='x')):
        game=False
        print('поздравляем, победил игрок №1')
    elif ((field[0][0] == field[0][1] == field[0][2]=='o') or (field[1][0] == field[1][1] == field[1][2] =='o')
    or (field[2][0] == field[2][1] == field[2][2] =='o')
    or (field[0][0] == field[1][0] == field[2][0] =='o')
    or (field[0][1] == field[1][1] == field[2][1] =='o')
    or (field[0][2] == field[1][2] == field[2][2] =='o')
    or (field[0][0] == field[1][1] == field[2][2] =='o')
    or (field[0][2] == field[1][1] == field[2][0] =='o')):
        game=False
        print('поздравляем, победил игрок №2')
    else:
        count_x = 0
        count_o = 0
        for row in field:
            for cell in row:
                if cell == 'x':
                    count_x += 1
                elif cell == 'o':
                    count_o += 1
        if count_x == 0:
            gamer1_motion()
        elif count_x>count_o:
            gamer2_motion()
        elif count_x+count_o==9:
            print('ничья!')
            game=False
        else:
            gamer1_motion()











