import os
import sys
from copy_tree import copy_recursive
from markdown_extraction import generate_page_recursive

def main() -> None:

    root = "/"
    if len(sys.argv) == 2:
        root = sys.argv[1]
    
    source = os.path.join(root, "static")
    dest = os.path.join(root, "public")
    copy_recursive(source, dest)

    template = os.path.join(root, "template.html")
    source = os.path.join(root, "content")
    dest =  os.path.join(root, "public")
    generate_page_recursive(source, template, dest)

if __name__ == "__main__":
    main()
