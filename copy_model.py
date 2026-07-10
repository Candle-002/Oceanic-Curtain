import shutil, os
src = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '窗帘海洋', 'hand_landmarker.task')
dst = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'static', 'hand_landmarker.task')
shutil.copy2(os.path.normpath(src), dst)
print(f'Copied {os.path.getsize(dst)} bytes')
