import json

def _format_line(words, max_width, is_last_line):
    if is_last_line or len(words) == 1:
        return " ".join(words) + " " * (max_width - len(" ".join(words)))

    all_words_length = sum(len(word) for word in words)
    total_spaces = max_width - all_words_length
    gaps = len(words) - 1
    spaces_per_gap = total_spaces // gaps
    extra_spaces = total_spaces % gaps

    formatted_line = words[0]
    for i in range(1, len(words)):
        formatted_line += " " * spaces_per_gap
        if i < gaps and extra_spaces > 0:
            formatted_line += " "
            extra_spaces -= 1
        formatted_line += words[i]

    return formatted_line

def full_justify(words, maxWidth):
    lines = []
    current_line_words = []
    current_line_length = 0

    for word in words:
        if current_line_length + len(word) + len(current_line_words) <= maxWidth:
            current_line_words.append(word)
            current_line_length += len(word)
        else:
            formatted_line = _format_line(current_line_words, maxWidth, False)
            lines.append(formatted_line)
            current_line_words = [word]
            current_line_length = len(word)

    if current_line_words:
        formatted_line = _format_line(current_line_words, maxWidth, True)
        lines.append(formatted_line)

    return json.dumps(lines)