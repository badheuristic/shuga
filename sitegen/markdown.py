def parse_blocks(source: str) -> str:
   blocks = []
   current_paragraph = []

   def finish_paragraph():
      if current_paragraph:
         text = " ".join(current_paragraph)
         blocks.append(f"<p>{text}</p>")
         current_paragraph.clear()

   # TODO: implement different heading levls 
   for line in source.splitlines():
      if line == "":
         finish_paragraph()
      elif line.startswith("# "):
         finish_paragraph()
         blocks.append(f"<h1>{line[2:]}</h1>")
      else:
         current_paragraph.append(line)

   finish_paragraph()
   return "\n".join(blocks)