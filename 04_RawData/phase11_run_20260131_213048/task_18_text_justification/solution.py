import json

def _format_line(words, max_width, is_last_line):
    if len(words) == 1 or is_last_line:
        line = ' '.join(words)
        return line.ljust(max_width)
    else:
        total_length = sum(len(word) for word in words)
        total_spaces = max_width - total_length
        gaps = len(words) - 1
        spaces_per_gap = total_spaces // gaps
        extra_spaces = total_spaces % gaps

        line = ''
        for i, word in enumerate(words):
            if i > 0:
                line += ' ' * (spaces_per_gap + (1 if i <= extra_spaces else 0))
            line += word
        return line


def full_justify(words, maxWidth):
    lines = []
    current_line_words = []
    current_line_length = 0

    for word in words:
        if len(' '.join(current_line_words + [word])) > maxWidth:
            formatted_line = _format_line(current_line_words, maxWidth, False)
            lines.append(formatted_line)
            current_line_words = [word]
            current_line_length = len(word)
        else:
            current_line_words.append(word)
            current_line_length += len(word) + 1

    if current_line_words:
        formatted_line = _format_line(current_line_words, maxWidth, True)
        lines.append(formatted_line)

    return json.dumps(lines)