import html

TAGS = {
    "*": "strong",
    "_": "em"
}

# writes text to the buffer of the last item in the stack
def out(stack: list[dict[str | None, list[str]]], text: str) -> None:
    stack[-1][1].append(text)

def unwind_to(stack: list[dict[str | None, list[str]]], k: int) -> None:
    # TODO: pop every frame above index k. write each one into the frame below it as plain text; delimiter + "".join(buffer)
    i = len(stack) - 1
    while i-1 != k:
        unwinded: str = stack[i][0] + "".join(stack[i][1])
        stack[i-1][1].append(unwinded)
        stack.pop()
        i -= 1

def parse_inline(text: str) -> str:
    stack = [(None, [])]

    i = 0
    while i < len(text):
        char = text[i]
        if char == "\\" and i + 1 < len(text): # check for escaped characters
            out(stack, html.escape(char))
            i += 2

        elif char == "`":
            buffer = []
            j = i + 1
            while j < len(text):
                if text[j] == "\\":
                    out(stack, html.escape(text[j]))
                    i += 2
                elif text[j] == "`":
                    break
                else:
                    buffer.append(text[j])
                    i += 1
            if j < len(text):
                out(stack, f"<code>{html.escape("".join(buffer))}</code>")
                i = j + 1
            else:
                i += 1

        elif char in TAGS:
            # TODO: search the stack from the top down (stop before index 0) for a frame whose delimiter == char.
            # if not found push (char, []), if found at k unwind_to(k), pop that frame then out(f"<(tag)>{joined buffer}</(tag)>")
            i += 1

        else:
            out(stack, html.escape(char))
            i += 1

    return "".join(stack[0][1])


def parse_blocks(source: str) -> str:
    blocks = []
    current_paragraph = []

    def finish_paragraph():
        if current_paragraph:
            text = " ".join(current_paragraph)
            blocks.append(f"<p>{text}</p>")
            current_paragraph.clear()

    for line in source.splitlines():
        if line == "":
            finish_paragraph()
        elif line.startswith("#") and "# " in line and not line.startswith("#######"):
            finish_paragraph()
            heading_level = 0
            c = line[0]
            while c == "#":
                heading_level += 1
                c = line[heading_level]
            blocks.append(f"<h{heading_level}>{line[heading_level + 1:].strip()}</h{heading_level}>")
        else:
            current_paragraph.append(line)

    finish_paragraph()
    return "\n".join(blocks)
