from copy_tree import copy_tree
from markdown_extraction import generate_page_recursive

def main() -> None:

    root = "/home/jhopkins2/workspace/bootdev/static_site_generator"
    source = "static"
    dest = "public"
    copy_tree(root, source, dest)

    template = "/home/jhopkins2/workspace/bootdev/static_site_generator/template.html"
    source = "/home/jhopkins2/workspace/bootdev/static_site_generator/content"
    dest =  "/home/jhopkins2/workspace/bootdev/static_site_generator/public"
    generate_page_recursive(source, template, dest)

if __name__ == "__main__":
    main()
