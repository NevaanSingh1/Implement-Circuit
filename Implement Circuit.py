def calculate_q(A, B, C):
  
    
    q_output = (A & B) | (A & C) | (B & C)
    return q_output


print("| A | B | C | Q |")
print("|---|---|---|---|")
for A in [0, 1]:
    for B in [0, 1]:
        for C in [0, 1]:
            Q = calculate_q(A, B, C)
            print(f"| {A} | {B} | {C} | {Q} |")
