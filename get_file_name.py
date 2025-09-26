import os
import time
import shutil

if __name__ == '__main__':
    _from_dir = os.path.join(os.path.sep, 'D', 'Media', 'Paris_Wedding')
    _names = ['精修', '要RAW格式']

    for _name in _names:
        for dirpath, _, filenames in os.walk(os.path.join(_from_dir, _name)):
            print("{} {}\n{} {}\n{} {}".format(type(dirpath), dirpath, type(_), _, type(filenames), filenames))
            with open(os.path.join(_from_dir, _name + '.txt'), "w", encoding="utf-8") as file:
                for filename in filenames:
                    file.write(os.path.splitext(filename)[0])
                    file.write('\n')
