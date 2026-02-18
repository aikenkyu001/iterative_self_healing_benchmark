import json

def full_justify(words: list[str], max_width: int) -> str:
    """
    Justifies a list of words to a specified maximum width.

    Args:
        words: A list of strings representing the words to justify.
        max_width: The maximum width of each line.

    Returns:
        A JSON string representing the justified lines.
    """
    result = []
    current_line = []
    num_of_letters = 0

    for word in words:
        if num_of_letters + len(word) + len(current_line) > max_width:
            spaces = max_width - num_of_letters
            gaps = len(current_line) - 1

            if len(current_line) == 1:
                result.append(current_line[0] + ' ' * spaces)
            elif gaps > 0:
                space_per_gap = spaces // gaps
                extra_spaces = spaces % gaps
                line = ""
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

    if current_line:
        last_line = " ".join(current_line)
        trail_spaces = max_width - len(last_line)
        result.append(last_line + ' ' * trail_spaces)

    return json.dumps(result)