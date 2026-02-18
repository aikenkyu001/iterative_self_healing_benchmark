```python
import json

def full_justify(words: list[str], max_width: int) -> str:
    result = []
    current_line = []
    num_of_letters = 0
    
    for word in words:
        if num_of_letters + len(word) + len(" ".join(current_line)) > max_width:
            spaces = max_width - num_of_letters
            gaps = len(current_line) - 1
            
            if len(current_line) == 1:
                result.append(current_line[0] + ' ' * (spaces))
            else:
                space_per_gap = spaces // gaps
                extra_spaces = spaces % gaps
                
                line = ''
                for i in range(gaps):
                    line += current_line[i]
                    line += ' ' * space_per_gap
                    if i < extra_spaces:
                        line += ' '
                
                line += current_line[-1]
                result.append(line)
            
            current_line = [word]
            num_of_letters = len(word)
        else:
            current_line.append(word)
            num_of_letters += len(word)
    
    last_line = " ".join(current_line)
    trail_spaces = max_width - len(last_line)
    result.append(last_line + ' ' * (trail_spaces))
    
    return json.dumps(result)