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
         heading_level = line.count('#')
         blocks.append(f"<h{heading_level}>{line[heading_level + 1:].strip()}</h{heading_level}>")
      else:
         current_paragraph.append(line)

   finish_paragraph()
   return "\n".join(blocks)