import math

def gate_distance(gate1, gate2):
    gate1, gate2 = gate1.upper(), gate2.upper()

    TERMINALS = ['A','B','C','D']
    # herfra
    gates_available = {'A':list(range(1,10)), 'B':list(range(1,8)), 'C':list(range(1,8)), 'D':list(range(1,10))}

    gate = {1:[gate1[0], int(gate1[1])], 2:[gate2[0], int(gate2[1])]}

    terminal1_is_valid, terminal2_is_valid = gate[1][0] in TERMINALS, gate[2][0] in TERMINALS
    if not terminal1_is_valid: raise ValueError(f'Terminal {gate[1][0]} does not exist')
    if not terminal2_is_valid: raise ValueError(f'Terminal {gate[2][0]} does not exist')

    gate_nr1_is_valid = gate[1][1] in gates_available[gate[1][0]]
    gate_nr2_is_valid = gate[2][1] in gates_available[gate[2][0]]

    if not gate_nr1_is_valid: raise ValueError(f'Gate {gate1} does not exist')
    if not gate_nr2_is_valid: raise ValueError(f'Gate {gate2} does not exist')

    # til her er optionelt check ifl opgaven

    t1 = TERMINALS.index(gate[1][0]) # giver placering af værdien
    t2 = TERMINALS.index(gate[2][0])

    terminal_skift_tid = abs(t1 - t2) * 4

    if terminal_skift_tid == 0: return f'Walking time {math.ceil(abs(gate[1][1] - gate[2][1]) * 0.8)} min'
    else:
        return f'Walking time {math.ceil(gate[1][1] * 0.8 + gate[2][1] * 0.8 + terminal_skift_tid)} min'