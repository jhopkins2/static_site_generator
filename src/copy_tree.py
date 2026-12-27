import os
import errno
import shutil

def copy_recursive(src: str, dest: str) -> None:
    if not os.path.exists(src):
        os.makedir(src)

    for item in os.listdir(src):
        new_src = os.path.join(src, item)
        new_dest = os.path.join(dest, item)
        if os.path.isfile(new_src):
            shutil.copy(new_src, new_dest)
        else:
            copy_recursive(new_src, new_dest)

if __name__ == "__main__":
   None
