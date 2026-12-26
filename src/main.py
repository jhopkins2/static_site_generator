from copy_tree import copy_tree

def main() -> None:
    copy_tree("/home/jhopkins2/workspace/bootdev/static_site_generator", "static", "public")

if __name__ == "__main__":
    main()
