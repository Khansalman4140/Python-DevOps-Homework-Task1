import shutil
for i in range(1, 6):
    shutil.copy("app.log", f"app_{i}.log")