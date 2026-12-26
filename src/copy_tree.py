import os
import errno
import shutil

# Relook at this whole thing and see if I can refactor it into something better than this shit

def search_function(root_path: str, dir_name: str, target_dir: str) -> list[tuple[str, str]]:
    dir_path = os.path.join(root_path, dir_name)
    if not os.path.exists(dir_path):
        raise FileNotFoundError(errno.ENOENT, os.strerror(errno.ENOENT), dir_name)

    files = []
    subdirs = []

    for item in os.listdir(dir_path):
        item_path = os.path.join(dir_path, item)
        if os.path.isfile(item_path):
            files.append((target_dir, item_path))

        if os.path.isdir(item_path):
            subdirs.append(item_path)

    for subdir in subdirs:
        files.extend(search_function(dir_path, subdir, os.path.join(target_dir, os.path.split(subdir)[1])))

    return files

def copy_function(root_path: str, items: tuple[str, str]):
    for target_dir, source_path in items:

        target_dir_path = os.path.join(root_path, target_dir)

        os.makedirs(target_dir_path, exist_ok=True)

        shutil.copy(source_path, target_dir_path)


def copy_tree(root: str, src_dir: str, target_dir):
    target_dir_path = os.path.join(root, target_dir)
    
    shutil.rmtree(target_dir_path)

    file_items = search_function(root, src_dir, target_dir)

    copy_function(root, file_items)

if __name__ == "__main__":
   None
