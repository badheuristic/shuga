def parse(source: str) -> str:
   lines = source.splitlines()
   ## we want it such that if we have a line that is not empty, we wrap it in <p> tags.
   ## and if we have an empty line, we close the previous 
   return lines