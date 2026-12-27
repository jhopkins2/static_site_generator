import os
from pathlib import Path
from block_functions import markdown_to_html_node

def extract_title(markdown: str) -> str:
    lines = markdown.split("\n")

    title = ""

    for line in lines:
        if line.startswith("# "):
            title = line
            break

    if not title:
        raise ValueError("Title not found")

    title = title[2:].strip()

    if not title:
        raise ValueError("Empty String")

    return title

def generate_page(from_path: str, template_path: str, dest_path: str, basepath: str | Path):
    print(f"Generating page from {from_path} to {dest_path} using {template_path}\n")

    with open(from_path, 'r') as f:
        from_content = f.read()

    with open(template_path, 'r') as f:
        template_content = f.read()

    html_content = markdown_to_html_node(from_content).to_html()
    title = extract_title(from_content)

    template_content = template_content.replace("{{ Title }}", title)
    template_content = template_content.replace("{{ Content }}", html_content)
    template_content = template_content.replace('href="/', f'href="{basepath}')
    template_content = template_content.replace('src="/', f'src="{basepath}')

    os.makedirs(os.path.dirname(dest_path), exist_ok=True)
    with open(dest_path, 'w') as f:
        f.write(template_content)

def generate_page_recursive(dir_path_content: str, template_path: str, dest_dir_path: str, basepath: str) -> None:
    contents = os.listdir(dir_path_content)
    for content in contents:
        content_path = os.path.join(dir_path_content, content)
        dest_content_path = os.path.join(dest_dir_path, content)
        if os.path.isfile(content_path):
            dest_content_path = Path(dest_content_path).with_suffix(".html")
            generate_page(content_path, template_path, dest_content_path, basepath)
        else:
            generate_page_recursive(content_path, template_path, dest_content_path, basepath)

if __name__ == "__main__":
    generate_page("/home/jhopkins2/workspace/bootdev/static_site_generator/content/index.md", "/home/jhopkins2/workspace/bootdev/static_site_generator/template.html", "/home/jhopkins2/workspace/bootdev/static_site_generator/public/index.html")
