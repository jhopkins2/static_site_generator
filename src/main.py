from copy_tree import copy_tree
from markdown_extraction import generate_page

def main() -> None:

    root = "/home/jhopkins2/workspace/bootdev/static_site_generator"
    source = "static"
    dest = "public"
    copy_tree(root, source, dest)

    source =  "/home/jhopkins2/workspace/bootdev/static_site_generator/content/index.md"
    template = "/home/jhopkins2/workspace/bootdev/static_site_generator/template.html"
    dest =  "/home/jhopkins2/workspace/bootdev/static_site_generator/public/index.html"
    generate_page(source, template, dest)

if __name__ == "__main__":
    main()
