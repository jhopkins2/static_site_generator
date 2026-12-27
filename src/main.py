from copy_tree import copy_tree
from markdown_extraction import generate_page

def main() -> None:

    root = "/home/jhopkins2/workspace/bootdev/static_site_generator"
    source = "static"
    dest = "public"
    copy_tree(root, source, dest)

    template = "/home/jhopkins2/workspace/bootdev/static_site_generator/template.html"
    
    source = "/home/jhopkins2/workspace/bootdev/static_site_generator/content/index.md"
    dest =  "/home/jhopkins2/workspace/bootdev/static_site_generator/public/index.html"

    gl_source =  "/home/jhopkins2/workspace/bootdev/static_site_generator/content/blog/glorfindel/index.md"
    gl_dest =  "/home/jhopkins2/workspace/bootdev/static_site_generator/public/blog/glorfindel/index.html"
    
    t_source =  "/home/jhopkins2/workspace/bootdev/static_site_generator/content/blog/tom/index.md"
    t_dest =  "/home/jhopkins2/workspace/bootdev/static_site_generator/public/blog/tom/index.html"

    m_source = "/home/jhopkins2/workspace/bootdev/static_site_generator/content/blog/majesty/index.md"
    m_dest =  "/home/jhopkins2/workspace/bootdev/static_site_generator/public/blog/majesty/index.html"
 
    c_source = "/home/jhopkins2/workspace/bootdev/static_site_generator/content/contact/index.md"
    c_dest =  "/home/jhopkins2/workspace/bootdev/static_site_generator/public/contact/index.html"

    generate_page(source, template, dest)
    generate_page(gl_source, template, gl_dest)
    generate_page(t_source, template, t_dest)
    generate_page(m_source, template, m_dest)
    generate_page(c_source, template, c_dest)

if __name__ == "__main__":
    main()
