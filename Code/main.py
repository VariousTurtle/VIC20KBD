import RPi.GPIO as GPIO
from evdev import UInput, ecodes as e
from time import sleep

GPIO.setmode(GPIO.BCM)
GPIO.setwarnings(False)
RESTORE = 5

all_keys = [k for k in e.KEY.keys() if k < e.KEY_MAX]


GPIO.setup(6, GPIO.OUT, initial=GPIO.HIGH)
GPIO.output(6, GPIO.HIGH)
# -- Columns -- 
col_7 = 14
col_6 = 15
col_5 = 18
col_4 = 23
col_3 = 24
col_2 = 25
col_1 = 8
col_0 = 7

GPIO.setup(col_7, GPIO.IN, pull_up_down=GPIO.PUD_DOWN)
GPIO.setup(col_6, GPIO.IN, pull_up_down=GPIO.PUD_DOWN)
GPIO.setup(col_5, GPIO.IN, pull_up_down=GPIO.PUD_DOWN)
GPIO.setup(col_4, GPIO.IN, pull_up_down=GPIO.PUD_DOWN)
GPIO.setup(col_3, GPIO.IN, pull_up_down=GPIO.PUD_DOWN)
GPIO.setup(col_2, GPIO.IN, pull_up_down=GPIO.PUD_DOWN)
GPIO.setup(col_1, GPIO.IN, pull_up_down=GPIO.PUD_DOWN)
GPIO.setup(col_0, GPIO.IN, pull_up_down=GPIO.PUD_DOWN)
GPIO.setup(RESTORE, GPIO.IN, pull_up_down=GPIO.PUD_DOWN)
# -- Rows --

row_7 = 12
row_6 = 16
row_5 = 20
row_4 = 21
row_3 = 17
row_2 = 27
row_1 = 22 
row_0 = 26

GPIO.setup(row_7, GPIO.OUT)
GPIO.setup(row_6, GPIO.OUT)
GPIO.setup(row_5, GPIO.OUT)
GPIO.setup(row_4, GPIO.OUT)
GPIO.setup(row_3, GPIO.OUT)
GPIO.setup(row_2, GPIO.OUT)
GPIO.setup(row_1, GPIO.OUT)
GPIO.setup(row_0, GPIO.OUT)

rows = [row_0,row_1,row_2,row_3,row_4,row_5,row_6,row_7]
colmns = [col_0,col_1,col_2,col_3,col_4,col_5,col_6,col_7]

matrix = {
    # row-colmn
    (0,0):'1',
    (0,1):'LEFT ARROW',
    (0,2):'CTRL',
    (0,3):'RUN/STOP',
    (0,4):'SPC',
    (0,5):'SUPER-KEY',
    (0,6):'q',
    (0,7):'2',
    (1,0):'3',
    (1,1):'w',
    (1,2):'a',
    (1,4):'z',
    (1,5):'s',
    (1,6):'e',
    (1,7):'4',
    (2,0):'5',
    (2,1):'r',
    (2,2):'d',
    (2,3):'x',
    (2,4):'c',
    (2,5):'f',
    (2,6):'t',
    (2,7):'6',
    (3,0):'7',
    (3,1):'y',
    (3,2):'g',
    (3,3):'v',
    (3,4):'b',
    (3,5):'h',
    (3,6):'u',
    (3,7):'8',
    (4,0):'9',
    (4,1):'i',
    (4,2):'j',
    (4,3):'n',
    (4,4):'m',
    (4,5):'k',
    (4,6):'o',
    (4,7):'0',
    (5,0):'+',
    (5,1):'p',
    (5,2):'l',
    (5,3):',',
    (5,4):'.',
    (5,5):':',
    (5,6):'@',
    (5,7):'-',
    (6,0):'BP',
    (6,1):'*',
    (6,2):';',
    (6,3):'/',
    (6,5):'=',
    (6,6):'UP ARROW',
    (7,0):'DEL',
    (7,1):'RETURN',
    (7,2):'RIGHT_KEY',
    (7,3):'DOWN_KEY',
    (7,4):'F1',
    (7,5):'F3',
    (7,6):'F5',
    (7,7):'F7'}

matrix_Shift = {
    (0,0):'!',
    (0,7):'"',
    (1,0):'#',
    (1,7):'$',
    (2,0):'%',
    (2,7):'&',
    (3,0):"'",
    (5,5):'(',
    (6,2):')',
    (5,3):'<',
    (5,4):'>',
    (6,3):'?',
    (4,0):')',  
    (3,7):'(',
    (7,4):'F2',
    (7,5):'F4',
    (7,6):'F6',
    (7,7):'F8',
    (6,6):'π',
    (6,7):'HOME',
    (7,2):'LEFT_KEY',
    (7,3):'UP_KEY'
}
key_map = {
    # Numbers
    '1': e.KEY_1,
    '!': e.KEY_1,
    '2': e.KEY_2,
    '"': e.KEY_2,
    '3': e.KEY_3,
    '#': e.KEY_3,
    '4': e.KEY_4,
    '$': e.KEY_4,
    '5': e.KEY_5,
    '%': e.KEY_5,
    '6': e.KEY_6,
    '7': e.KEY_7,
    '&': e.KEY_7,
    '8': e.KEY_8,
    '*': e.KEY_KPASTERISK,
    '9': e.KEY_9,
    '(': e.KEY_9,
    '0': e.KEY_0,
    ')': e.KEY_0,

    # Lowercase letters
    'a': e.KEY_A,
    'b': e.KEY_B,
    'c': e.KEY_C,
    'd': e.KEY_D,
    'e': e.KEY_E,
    'f': e.KEY_F,
    'g': e.KEY_G,
    'h': e.KEY_H,
    'i': e.KEY_I,
    'j': e.KEY_J,
    'k': e.KEY_K,
    'l': e.KEY_L,
    'm': e.KEY_M,
    'n': e.KEY_N,
    'o': e.KEY_O,
    'p': e.KEY_P,
    'q': e.KEY_Q,
    'r': e.KEY_R,
    's': e.KEY_S,
    't': e.KEY_T,
    'u': e.KEY_U,
    'v': e.KEY_V,
    'w': e.KEY_W,
    'x': e.KEY_X,
    'y': e.KEY_Y,
    'z': e.KEY_Z,

    # Uppercase letters
    'A': e.KEY_A,
    'B': e.KEY_B,
    'C': e.KEY_C,
    'D': e.KEY_D,
    'E': e.KEY_E,
    'F': e.KEY_F,
    'G': e.KEY_G,
    'H': e.KEY_H,
    'I': e.KEY_I,
    'J': e.KEY_J,
    'K': e.KEY_K,
    'L': e.KEY_L,
    'M': e.KEY_M,
    'N': e.KEY_N,
    'O': e.KEY_O,
    'P': e.KEY_P,
    'Q': e.KEY_Q,
    'R': e.KEY_R,
    'S': e.KEY_S,
    'T': e.KEY_T,
    'U': e.KEY_U,
    'V': e.KEY_V,
    'W': e.KEY_W,
    'X': e.KEY_X,
    'Y': e.KEY_Y,
    'Z': e.KEY_Z,

    # Symbols
    '+': e.KEY_EQUAL,
    '-': e.KEY_MINUS,
    '=': e.KEY_EQUAL,
    ';': e.KEY_SEMICOLON,
    ':': e.KEY_SEMICOLON,
    '/': e.KEY_SLASH,
    '?': e.KEY_SLASH,
    ',': e.KEY_COMMA,
    '<': e.KEY_COMMA,
    '.': e.KEY_DOT,
    '>': e.KEY_DOT,
    '@': e.KEY_APOSTROPHE,
    "'": e.KEY_APOSTROPHE,

    # VIC-20 special keys
    'BP': e.KEY_3,
    'SPC': e.KEY_SPACE,
    'LEFT ARROW': e.KEY_TAB,
    'UP ARROW': e.KEY_UP,
    'CTRL': e.KEY_LEFTCTRL,
    'RUN/STOP': e.KEY_ESC,
    'SUPER-KEY': e.KEY_LEFTMETA,
    'HOME': e.KEY_HOME,
    'DEL': e.KEY_BACKSPACE,
    'RETURN': e.KEY_ENTER,
    'RIGHT_KEY': e.KEY_RIGHT,
    'DOWN_KEY': e.KEY_DOWN,
    'UP_KEY':e.KEY_UP,
    'LEFT_KEY':e.KEY_LEFT,

    # Function keys
    'F1': e.KEY_F1,
    'F2': e.KEY_F2,
    'F3': e.KEY_F3,
    'F4': e.KEY_F4,
    'F5': e.KEY_F5,
    'F6': e.KEY_F6,
    'F7': e.KEY_F7,
    'F8': e.KEY_F8,

    'π': e.KEY_P
}

for row in rows:
    GPIO.output(row, GPIO.LOW)

def checkforkeystrokes():

    if GPIO.input(RESTORE):
        return 'RESTORE'

    Shift = False
    Ctrl = False

    for row in rows:
        GPIO.output(row, GPIO.HIGH)
        for colmn in colmns:
            if GPIO.input(colmn):
                key_pair = (rows.index(row),colmns.index(colmn))

                if key_pair == (6,4) or key_pair == (1,3) :
                    Shift = True
                if key_pair == (0,2):
                    Ctrl = True

        GPIO.output(row, GPIO.LOW)

    for row in rows:
        GPIO.output(row, GPIO.HIGH)
        try:
            for colmn in colmns:
                if GPIO.input(colmn):
                    key_pair = (rows.index(row),colmns.index(colmn))

                    if key_pair in [(0,2), (6,4), (1,3)]:
                        continue

                    if Shift and key_pair in matrix_Shift:
                        return matrix_Shift[key_pair], Shift, Ctrl

                    elif Shift and key_pair in matrix and matrix[key_pair].isalpha():
                        return matrix[key_pair].upper(), Shift, Ctrl

                    elif key_pair in matrix:
                        return matrix[key_pair], Shift, Ctrl

        finally:
            GPIO.output(row, GPIO.LOW)

    return None
with UInput() as ui:      
    while True:
        key = checkforkeystrokes()
        if key is not None and key !='RESTORE':
            shift = key[1]
            ctrl = key[2]
            keycode = key_map[key[0]]

            if shift:
                ui.write(e.EV_KEY, e.KEY_LEFTSHIFT, 1)
            
            if ctrl:
                ui.write(e.EV_KEY,e.KEY_LEFTCTRL,1)

            ui.write(e.EV_KEY, keycode,1)
            ui.syn()
            ui.write(e.EV_KEY, keycode,0)   
            sleep(0.15)

            if shift:
                ui.write(e.EV_KEY, e.KEY_LEFTSHIFT, 0)
            if ctrl:
                ui.write(e.EV_KEY,e.KEY_LEFTCTRL,0)
            
            ui.syn()
        
        
            








