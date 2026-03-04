
import re

text = """this is **bold** text
        this is text ends with **bold text**
        this has none
        **starts with** bold
         
         """

bold = re.split('\*\*(.+)\*\*', text)
                  
print(bold)  